"""Publish through Instagram's official Graph API (Content Publishing).

Needs a Professional (Creator or Business) Instagram account and a long-lived
access token. No passwords are ever used. Media must be reachable at public
URLs; images must be JPEG.

Environment:
  IG_USER_ID       the Instagram professional account id
  IG_ACCESS_TOKEN  long-lived token with instagram_business_content_publish
                   (or instagram_content_publish via Facebook Login)
                   Or, instead: the token saved as a network secret for the Graph host (the session's
                   proxy adds it as "Authorization: Bearer ..."), with content/auth_mode.json saying
                   {"mode": "proxy", "host": "<the Graph host>"}. The code then never holds the token.
  IG_GRAPH_HOST    graph.instagram.com (Instagram Login, default) or
                   graph.facebook.com (Facebook Login)
  IG_API_VERSION   default v23.0
"""
from __future__ import annotations

import json
import os
import time
import urllib.error
from pathlib import Path
import urllib.parse
import urllib.request


class GraphError(RuntimeError):
    pass


HOLD = Path(__file__).resolve().parent.parent / "content" / "API_HOLD"
AUTH_MODE = Path(__file__).resolve().parent.parent / "content" / "auth_mode.json"
# a placeholder in the header the proxy fills: it replaces this with the saved network secret
PROXY_AUTH = "Bearer set-by-proxy"


def proxy_host():
    """The Graph host whose token is a network secret added by the session's proxy, or "" (content/auth_mode.json,
    written once get_environment lists the secret and `python -m atlas token` passed with it)."""
    try:
        mode = json.loads(AUTH_MODE.read_text())
    except (OSError, ValueError):
        return ""
    return mode.get("host", "") if mode.get("mode") == "proxy" else ""
HOLD_HOURS = 3


def _set_hold(reason):
    from datetime import datetime, timedelta, timezone
    until = datetime.now(timezone.utc) + timedelta(hours=HOLD_HOURS)
    HOLD.write_text(json.dumps({"until": until.isoformat(timespec="seconds"), "reason": reason[:300]}) + "\n")


def _check_hold():
    """No API calls while a hold from a recent 429 or OAuthException is in force (delete content/API_HOLD to lift it)."""
    if not HOLD.exists():
        return
    from datetime import datetime, timezone
    hold = json.loads(HOLD.read_text())
    if datetime.now(timezone.utc) < datetime.fromisoformat(hold["until"]):
        raise GraphError(f"API on hold until {hold['until']} after: {hold['reason'][:120]}")


class Publisher:
    def __init__(self, user_id=None, token=None, host=None, version=None, dry_run=False):
        self.user_id = user_id or os.environ.get("IG_USER_ID", "")
        self.token = token or os.environ.get("IG_ACCESS_TOKEN", "")
        self.host = host or os.environ.get("IG_GRAPH_HOST", "graph.instagram.com")
        self.version = version or os.environ.get("IG_API_VERSION", "v23.0")
        self.dry_run = dry_run
        # with no token in the environment, use the network secret if one was confirmed for this very host
        self.proxy = not self.token and proxy_host() == self.host
        if not dry_run and not (self.user_id and (self.token or self.proxy)):
            raise GraphError("Set IG_USER_ID and IG_ACCESS_TOKEN, or save the token as a network secret "
                             "(see docs/PUBLISHING.md).")
        if dry_run and not self.user_id:
            self.user_id = "<IG_USER_ID>"
        self._fake = 0
        self.publish_issue = ""   # what the last media_publish dropped, if anything (see _publish)

    def _call(self, method, path, **params):
        url = f"https://{self.host}/{self.version}/{path}"
        if not self.dry_run:
            _check_hold()
        if self.dry_run:
            shown = {k: (v[:60] + "…" if isinstance(v, str) and len(v) > 60 else v) for k, v in params.items()}
            print(f"[dry-run] {method} {url} {json.dumps(shown, ensure_ascii=False)}")
            self._fake += 1
            return {"id": f"dry{self._fake}", "status_code": "FINISHED"}
        headers = self._auth(params)
        data = urllib.parse.urlencode(params).encode()
        if method == "GET":
            req = urllib.request.Request(url + "?" + data.decode(), headers=headers)
        else:
            req = urllib.request.Request(url, data=data, method=method, headers=headers)
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                return json.loads(r.read())
        except urllib.error.HTTPError as e:
            body = e.read().decode(errors="replace")
            try:
                code = json.loads(body).get("error", {}).get("code")
            except ValueError:
                code = None
            # rate limits (4, 17, 32, 613), a dead token (190), access blocked (200), action blocked (368): back off.
            # An invalid parameter (100) is our mistake, not Meta's verdict, so it doesn't stop posting.
            if e.code == 429 or code in (4, 17, 32, 190, 200, 368, 613):
                _set_hold(body)
            raise GraphError(f"{e.code} {body}") from None

    def _auth(self, params):
        """Add the token to a request: the access_token parameter, or in proxy mode the header the proxy fills
        (a dummy access_token parameter would override the header, so none is sent)."""
        if self.proxy:
            return {"Authorization": PROXY_AUTH}
        params["access_token"] = self.token
        return {}

    def check_token(self):
        """Who the token belongs to ({"username", "id"}): a GET of /me, which fails (code 190) if the token is dead.
        Never returns, prints or stores the token itself."""
        me = self._call("GET", "me", fields="id,username")
        return {"username": me.get("username", ""), "id": me.get("id", "")}

    def refresh_token(self):
        """Extend the token by about 60 days. Returns {"days_left", "same_token"}; raises GraphError("refresh
        failed: ...") if Meta refuses.

        Meta refreshes only a long-lived token that is "at least 24 hours old but has not expired" (the
        refresh_access_token reference), and doesn't say what a younger one gets: reports differ between the same
        token handed back and an "Invalid OAuth access token" error, whose code is 190. So a refusal here says
        nothing about whether the token works (check_token does), and it doesn't set API_HOLD, which would stop
        posting for 3 h (DIAGNOSIS 22 Dec). Never returns, prints or stores the token itself."""
        if "graph.instagram.com" not in self.host:
            raise GraphError("refresh_access_token is for Instagram Login tokens (graph.instagram.com) only")
        if not self.dry_run:
            _check_hold()
        q = {"grant_type": "ig_refresh_token"}
        headers = self._auth(q)
        url = f"https://{self.host}/refresh_access_token?" + urllib.parse.urlencode(q)
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=60) as r:
                data = json.loads(r.read())
        except urllib.error.HTTPError as e:
            raise GraphError(f"refresh failed: {e.code} {e.read().decode(errors='replace')[:200]}") from None
        except (urllib.error.URLError, OSError, ValueError) as e:
            raise GraphError(f"refresh failed: {type(e).__name__}") from None
        # a 200 that isn't the documented reply (access_token, token_type, expires_in) is no refresh either: read as
        # one, it would record 0 days left or "a NEW token", and the routine would throw a working token away
        try:
            days = int(data["expires_in"]) // 86400
        except (TypeError, KeyError, ValueError):
            days = 0
        if days <= 0:
            keys = sorted(data) if isinstance(data, dict) else type(data).__name__
            raise GraphError(f"refresh failed: unexpected reply (keys {keys})")
        # in proxy mode the code never sees the saved token, so it can't tell whether the refresh changed it;
        # nor can it when the reply leaves the token out
        same = None if self.proxy or "access_token" not in data else data["access_token"] == self.token
        data.clear()
        return {"days_left": days, "same_token": same}

    def _wait(self, container, timeout=600):
        start = time.time()
        while True:
            st = self._call("GET", container, fields="status_code,status").get("status_code")
            if st == "FINISHED":
                return
            if st in ("ERROR", "EXPIRED"):
                raise GraphError(f"container {container} {st}")
            if time.time() - start > timeout:
                raise GraphError(f"container {container} not ready after {timeout}s")
            time.sleep(5)

    def _publish(self, container):
        self._wait(container)
        r = self._call("POST", f"{self.user_id}/media_publish", creation_id=container)
        # a partial success: the media is up but part of the request was dropped (config_issue CAPTION_NOT_ATTACHED or
        # USER_TAGGING_FAILURE; caption_add_on_attachment_status for a failed poll or prompt). Both are omitted when
        # there is nothing to report (Meta's media_publish reference, read 30 Dec 2026)
        self.publish_issue = ", ".join(f"{k} {r[k]}" for k in ("config_issue", "caption_add_on_attachment_status")
                                       if r.get(k))
        return r["id"]

    def carousel(self, image_urls, caption):
        children = [self._call("POST", f"{self.user_id}/media", image_url=u, is_carousel_item="true")["id"]
                    for u in image_urls]
        for c in children:
            self._wait(c)
        parent = self._call("POST", f"{self.user_id}/media", media_type="CAROUSEL",
                            children=",".join(children), caption=caption)["id"]
        return self._publish(parent)

    def image(self, image_url, caption):
        c = self._call("POST", f"{self.user_id}/media", image_url=image_url, caption=caption)["id"]
        return self._publish(c)

    def reel(self, video_url, caption, cover_url=None, audio_name=None):
        params = dict(media_type="REELS", video_url=video_url, caption=caption, share_to_feed="true")
        if cover_url:
            params["cover_url"] = cover_url
        if audio_name:
            params["audio_name"] = audio_name      # names the original audio; can only be set once
        try:
            c = self._call("POST", f"{self.user_id}/media", **params)["id"]
        except GraphError as e:
            if not audio_name or "audio" not in str(e).lower():
                raise
            params.pop("audio_name")
            c = self._call("POST", f"{self.user_id}/media", **params)["id"]
        try:
            return self._publish(c)
        except GraphError as e:
            # Meta sometimes fails a container with a bare ERROR while the file serves fine
            # (Milo, 5 Nov: the same URL published on the next try). Retry once with a new container.
            if not str(e).endswith(" ERROR"):
                raise
            time.sleep(30)
            c = self._call("POST", f"{self.user_id}/media", **params)["id"]
            return self._publish(c)

    def reel_file(self, path, caption, cover_url=None):
        """Upload a local video straight to Meta (resumable upload), no public URL needed."""
        if self.proxy:
            raise GraphError("reel_file needs IG_ACCESS_TOKEN: the network secret is sent only to the Graph host, "
                             "not to rupload.facebook.com; post by video_url instead")
        params = dict(media_type="REELS", upload_type="resumable", caption=caption, share_to_feed="true")
        if cover_url:
            params["cover_url"] = cover_url
        c = self._call("POST", f"{self.user_id}/media", **params)
        container = c["id"]
        uri = c.get("uri") or f"https://rupload.facebook.com/ig-api-upload/{self.version}/{container}"
        data = open(path, "rb").read()
        if self.dry_run:
            print(f"[dry-run] POST {uri} ({len(data):,} bytes)")
        else:
            req = urllib.request.Request(uri, data=data, method="POST", headers={
                "Authorization": f"OAuth {self.token}", "offset": "0", "file_size": str(len(data))})
            try:
                with urllib.request.urlopen(req, timeout=300) as r:
                    json.loads(r.read())
            except urllib.error.HTTPError as e:
                raise GraphError(f"upload {e.code} {e.read().decode(errors='replace')}") from None
        return self._publish(container)

    def username(self):
        return self._call("GET", self.user_id, fields="username").get("username", "")

    def recent_media(self, limit=10):
        return self._call("GET", f"{self.user_id}/media", fields="id,caption,timestamp,permalink", limit=limit).get("data", [])

    def comment(self, media_id, message):
        return self._call("POST", f"{media_id}/comments", message=message)["id"]

    def recent_comments(self, media_id):
        return self._call("GET", f"{media_id}/comments", fields="id,text,username,timestamp").get("data", [])
