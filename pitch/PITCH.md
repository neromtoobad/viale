# Viale: finalist pitch runbook

From Giles (Encode), Dec 16: Viale is a **finalist** in the Concordium Trusted Agents Hackathon. We pitch **4th of 8**: payonce, Byline, Fairseat, **Viale**, OpenTab, XSignals, DEPLACE, Trusted Checkout.

| What | UTC | Lagos (WAT) | Where |
|---|---|---|---|
| Practice pitch (at least one of us must join) | Thu 17 Dec 16:00 | **Thu 17 Dec 17:00** | [practice event page](https://www.encodeclub.com/programmes/concordium-trusted-agents-hackathon/events/invite-only-practice-pitch-session) |
| Finale (Concordium announces winners) | Fri 18 Dec 16:00 | **Fri 18 Dec 17:00** | [finale event page](https://www.encodeclub.com/programmes/concordium-trusted-agents-hackathon/events/demo-day-finale) |

Both pages are 1 hour long. Neither showed a join button when checked on Dec 16. Sign in at encodeclub.com (account neromtoobad) and open the page shortly before the start; the call link should appear there. If it doesn't appear 10 minutes before, reply to Giles's email.

Judges at the finale: Peter Marirosans (CTO, Concordium), Andy Nelson (Director of Engineering, Concordium), Theo Bachmann (Concordium).

## The rules (from the email)

- **Strictly 2 minutes**, slides only, **no live demo**.
- A 2-minute video is allowed if sent to Giles beforehand, but they prefer a live pitch.
- One person presents.
- Use **Google Chrome** (not Brave).
- Join early. **Raise your hand** and type in the chat: `Hey - I'm Dimeji from Viale, looking forward to pitching.`
- When called, start immediately with the slides already open and ready to share.
- **Reply to Giles to confirm** (draft below).

## The slides

- Live: **https://viale.nerom.site/pitch** (7 slides, keys → / ←). Redesigned Dec 16: one idea per slide, big serif type, brown and cream only, real screens.
- Slide 5 plays a 10-second silent clip of a real errand on testnet (4× speed, from the demo recording). It starts by itself when the slide opens; the €1.80 line appears when it ends. Keep talking over it. Clip: `public/pitch/errand-4x.mp4`.
- Presenter window: press **P** on the slides, or open https://viale.nerom.site/pitch?presenter. It shows the script, a 2:00 clock, and when to leave each slide. **Share only the slides tab, never the presenter window.**
- Offline backup: `pitch/viale-pitch.pdf` (same 7 slides, the clip as its last frame). If the site or Wi-Fi fails, open it in Chrome and share that tab.
- The full 11-slide deck stays at /deck for anyone who wants more.
- Sources on the slides: the $3.5 billion is the FTC's 2025 Consumer Sentinel impostor-scam total (press release, June 2026). 74 projects and nine wins are from morenikeji.nerom.site and nerom.site.

## Setup, 15 minutes before

1. Chrome, signed in to encodeclub.com. Close other tabs, mute notifications (Focus / Do Not Disturb).
2. Tab 1: https://viale.nerom.site/pitch (on slide 1). Tab 2: the Encode call.
3. Press **P** to open the presenter window; put it beside the call, out of the shared area.
4. Do a test share of **the slides tab only** (Chrome → Share a tab). Check the slides fill the share.
5. Headphones, mic check, charger plugged in, phone hotspot ready as Wi-Fi backup.
6. Raise your hand and post the chat line.
7. When Fairseat (3rd) starts, click into the slides tab. When called: share, say the first line, press → to start the clock.

## The script (237 words, about 1:43 at a calm pace)

Leave-by times are cumulative. Finishing early is fine; going over 2:00 is not.

**1 · $3.5 billion (leave by 0:15)**
Last year, Americans reported losing three and a half billion dollars to impostors: people who said they were someone they weren't. Next, our AI agents do the buying. And an agent can't see a face.

**2 · I'm Dimeji (0:31)**
I'm Dimeji: a mechatronics engineer, an AI-native builder, and a speaker for 1TalentAfrica. I've shipped 74 projects by directing AI agents and won nine hackathons. When an agent spends my money, I need to know who it's paying.

**3 · Two shops. One name. (0:44)**
So we built a street of shops on Concordium, and planted a copycat. Same name, cheaper, and a valid Verified by Concordium badge. A badge proves the card. Not the owner.

**4 · Viale checks the owner (1:02)**
Viale checks the owner, not the name. Is the shop in the Agent Registry? Does a verified business own it? Can that business prove its legal name in zero knowledge? The copycat's owner is a person. The agent walks away. Zero spent.

**5 · A real errand, the clip plays (1:19)**
Here's a real errand on testnet. Claude finds the shop and asks for a price, but never picks the amount. The owner signs the quote, code checks it on chain, pays exactly one euro eighty over x402, and seals the log.

**6 · 30 of 1,800 · 18 of 18 (1:34)**
Today, only 30 of 1,800 agents in the registry have a verified business behind them. Any agent can run our check, over MCP or A2A. And one command re-checks all eighteen of our claims.

**7 · Close (1:42)**
Mainnet is mostly configuration. Viale: no agent should pay a shop it can't check. Thank you.

If you are running long: on slide 2, drop "and a speaker for 1TalentAfrica". On slide 6, drop "over MCP or A2A". Never cut the last line.

If asked about the $3.5 billion: it is the FTC's reported US impostor-scam loss for 2025, all channels, not agent payments. The point is that impersonation is already the biggest scam, and agents will face it without eyes.

## Numbers you may be asked (all checked Dec 16)

| Number | Source |
|---|---|
| 1,800 active agents in registry <12802,0>, 30 owned by a business identity (11 business owner accounts) | live `/mcp` tool `registry_owners`, measured 2026-12-16 11:51 UTC |
| 18 of 18 claims pass | `npm run check:live`, Dec 16 |
| 36 testnet transactions in evidence/, all finalized | check:live C6 |
| 10 errand logs, each matching its on-chain seal | check:live C8 |
| Copycat #1406 (personal ID) vs real Bottle Shop #1526 and Viale Flowers #1527 (Global FinReg business ID, "Viale Street Test ApS", DK) | C3, C16 |
| €1.80 bouquet: payment bd9b81…, seal 4492d5… | evidence/ |
| 34 tests, 17 on the payment guards | repo |

## Likely judge questions, with short answers

**Isn't this just a lookup? Why does it need the chain?**
The check reads three things only the chain can vouch for: the registry entry and its pinned card hash, which identity provider stands behind the owner account, and a zero-knowledge proof of the business's legal name tied to that registry token. A database would be our word; this is Concordium's.

**What stops the model from overpaying or paying the wrong wallet?**
The model can't pass an amount. pay_shop takes only a quote id. Code refuses unless the quote is signed by the shop owner's on-chain key, pays the registry's listed wallet, fits the limits the person signed, hasn't expired, and hasn't been paid before.

**What if a copycat registers somewhere else in the registry, not on your street?**
Before every payment, code searches the whole registry for the shop's name (the registry search doesn't match names, so we index every card every 10 minutes). If two different businesses claim one name, it pays neither.

**Why the till account / who holds keys?** (an honest limit)
On testnet, EUDemo is allow-listed, so shops are paid into one allow-listed till account. On mainnet, shops are paid straight to their business accounts. Shop keys and the payment facilitator move off the errand server: that's on the mainnet slide.

**Is 18+ live?**
The 18+ proof works from the Concordium Browser Wallet and verifies on chain (C17), but the App Store ID app couldn't connect to a testnet request, so it's not part of the default live errand. We told Concordium in feedback.md.

**Business model?**
A small fee per errand, and paid checks above a free tier for agent platforms that call the check before they pay.

**Who uses it first?**
Agent platforms that pay other agents: they call /check or MCP check_agent before paying. And businesses that want agent customers register with a business identity and sign their own prices.

**What would you build next with a grant?**
Mainnet registry and Global FinReg, a regulated euro token, limits held on chain instead of our server, and shops hosting their own agents.

## Reply to Giles (SENT Dec 16, 13:07 UTC, reply-all in his thread)

> Hi Giles,
>
> Thank you, that's great news. Confirming I'll be at both the practice session on Thursday 17th and the finale on Friday 18th at 4pm UTC, presenting live for Viale.
>
> Best,
> Dimeji

## Practice log

| When | Time | Notes |
|---|---|---|
| | | |
