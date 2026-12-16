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

- Live: **https://viale.nerom.site/pitch** (6 slides, keys → / ←).
- Presenter window: press **P** on the slides, or open https://viale.nerom.site/pitch?presenter. It shows the script, a 2:00 clock, and when to leave each slide. **Share only the slides tab, never the presenter window.**
- Offline backup: `pitch/viale-pitch.pdf` (same 6 slides). If the site or Wi-Fi fails, open it in Chrome and share that tab.
- The full 11-slide deck stays at /deck for anyone who wants more.

## Setup, 15 minutes before

1. Chrome, signed in to encodeclub.com. Close other tabs, mute notifications (Focus / Do Not Disturb).
2. Tab 1: https://viale.nerom.site/pitch (on slide 1). Tab 2: the Encode call.
3. Press **P** to open the presenter window; put it beside the call, out of the shared area.
4. Do a test share of **the slides tab only** (Chrome → Share a tab). Check the slides fill the share.
5. Headphones, mic check, charger plugged in, phone hotspot ready as Wi-Fi backup.
6. Raise your hand and post the chat line.
7. When Fairseat (3rd) starts, click into the slides tab. When called: share, say the first line, press → to start the clock.

## The script (239 words, about 1:45 at a calm pace)

Leave-by times are cumulative. Finishing early is fine; going over 2:00 is not.

**1 · Cover (leave by 0:16)**
Hi, I'm Dimeji from Viale. You send your AI agent to buy a small bouquet. It finds a shop and it's about to pay. Viale is the check it runs on Concordium before any money moves.

**2 · Who is your agent about to pay? (0:34)**
A name proves nothing: anyone can register an agent called The Bottle Shop. The Verified by Concordium badge proves the card hasn't changed, not who owns it. Today, only 30 of 1,800 active testnet agents are owned by a verified business.

**3 · The copycat (0:56)**
So we planted a copycat on our own street: same name, cheaper, valid badge. Viale reads each owner's identity on chain. The real shop's owner holds a business identity and proves its legal name in zero knowledge. The copycat's owner is a person, so the agent walks away. Zero euros spent.

**4 · The model asks. Code decides. (1:17)**
The model asks, code decides. Claude finds shops through the Registry MCP, but it never picks an amount. The owner signs the price, code checks that signature on chain, pays exactly that over x402 in a euro token with sponsored fees, and seals the errand log on chain.

**5 · Any agent can run it (1:33)**
And any agent can run the same check on any of the 1,800 agents, over MCP or A2A. Don't take our word for it: one command re-checks eighteen claims against testnet. Today, eighteen of eighteen pass.

**6 · Path to mainnet (1:44)**
Mainnet is mostly configuration: the mainnet registry, a regulated euro, shops running their own agents. Viale: no agent should pay a shop it can't check. Thank you.

If you are running long: on slide 4, drop "with sponsored fees". On slide 5, drop "over MCP or A2A". Never cut the last line.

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
