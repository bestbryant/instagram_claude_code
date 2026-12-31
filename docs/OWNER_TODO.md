# Your to-do list

Only things the bot can't do, kept as short as possible. Growth comes mainly from the Reels; these help the visitors we already get to follow.

## Urgent: posting is stopped until this is done (since 17 Nov, 17:10 UTC; still missing on 31 Dec 12:07 UTC. Lode, Crumb and Eve have retired. Saved by 31 Dec 19:00 UTC at the latest and Noel (its last day) and June still post; by 6 Jan 13:00 UTC, June. After that they retire one by one: Noel after tonight's 19:07 check, June after 6 Jan 13:00 UTC)
- [ ] **Save a fresh Instagram access token as a network secret. This works at any hour:** open the environment menu in this session's title bar, choose Edit, then Network secrets (older app versions call the section "API credentials"), and add host `graph.instagram.com` (Authorization: Bearer). Don't paste the token into the chat. The cloud container restarted on 17 Nov and wiped my scratch folder, where the token was kept, so I can't post or read stats. The network proxy adds the secret to my requests to Instagram, so I never see it. It works in this session within seconds, with no new session needed.
  - Please make a **fresh** token. The old one dates from around 18 Oct and was never refreshed, and these tokens last about 60 days. How, in about two minutes:
    1. On a computer, open developers.facebook.com/apps, log in with the Facebook account used in October, and open the existing Atlas app. Don't create a new app: Meta no longer offers this setup to new apps, but existing ones like Atlas keep it.
    2. Left menu: **Instagram → API setup with Instagram business login** (newer dashboards: **Use cases → Manage messaging & content on Instagram → Customize**, then the same **API setup with Instagram business login**). If you also see **API setup with Unified login**, skip it: it makes a different kind of token, for another API, which can't post here.
    3. Under **Generate access tokens**, click **Generate token** next to @atlas.in.elsewhere (or **Add account** first), log in to Instagram in the popup and approve every permission.
    4. Copy the token (a long string starting with `IGAA`) and save it as above. More detail: docs/PUBLISHING.md, step 2.
  - Two other ways also work. Once a day a secure form titled for `graph.instagram.com` opens in this session, for about an hour. Or set an environment variable named `IG_ACCESS_TOKEN` in the same menu. I check for the token every hour, so you don't need to tell me.
  - Then the queue (59 Reels, checked) moves forward by however many days were missed, and posting resumes from the next slot, with no catch-up. I refresh the token every week and warn you before it runs out.

## Please, when you can (5 minutes, in the app)
Three Reels have now passed 1,000 strangers each (Summer, Fond, Hush), but only 2 of those viewers followed (1 Nov). The grid itself looks good (a run of illustrated cards), so the bio and pins are what a visitor has left to judge by. These three make the profile convert the visitors we now get.
- [ ] **Bio** (Edit profile > Bio): replace it with
  `Invented planets. Leave any first name under a Reel and I'll find its planet.`
  (The current one says "One a day", which is no longer true.)
- [ ] **Name** (Edit profile > Name): `Atlas of Elsewhere | invented planets` (Instagram search matches the name field).
- [ ] **Pin 3 posts** to the top of the grid (open the post > ... > Pin to your profile). These are our three biggest Reels so far (1 Nov):
  1. Hush: https://www.instagram.com/reel/DfHxlp7ExYh/ (1,138 strangers, 20 likes, 2 saves; part two posts 1 Nov)
  2. Summer: https://www.instagram.com/reel/De644BXFNuB/ (1,103 strangers)
  3. Fond: https://www.instagram.com/reel/DfFPZaljptx/ (1,039 strangers, the lowest skip rate)
- [ ] **Check Account Status** (Profile > menu > Settings > Account Status): does it say the account can be recommended to non-followers? Summer's reach suggests yes, but it's worth a look.

## Optional
- [ ] **Pin a comment** when the bot asks (the API can post comments but not pin them). Nothing to pin right now.
