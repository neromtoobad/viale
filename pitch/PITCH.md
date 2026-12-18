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
- Join early. **Raise your hand** and type in the chat: `Hey - I'm Nerom from Viale, looking forward to pitching.`
- When called, start immediately with the slides already open and ready to share.
- **Reply to Giles to confirm** (draft below).

## The slides

- Live: **https://viale.nerom.site/pitch** (8 slides, keys → / ←). Redesigned Dec 16, reordered to lead with the registry census, then (Dec 16, evening) the intro slide lost the photo and numbers and slide 7 "Next: mainnet" was added: one idea per slide, big serif type (Fraunces, with Hanken Grotesk and IBM Plex Mono since Dec 16), brown and cream only, real screens.
- Slide 6 plays a 10-second silent clip of a real errand on testnet (4× speed, from the demo recording). It starts by itself when the slide opens; the €1.80 line appears when it ends. Keep talking over it. Clip: `public/pitch/errand-4x.mp4`.
- Presenter window: press **P** on the slides, or open https://viale.nerom.site/pitch?presenter. It shows the script, a 2:00 clock, and when to leave each slide. **Share only the slides tab, never the presenter window.**
- Offline backup: `pitch/viale-pitch.pdf` (same 8 slides, the clip as its last frame). If the site or Wi-Fi fails, open it in Chrome and share that tab.
- The full 11-slide deck stays at /deck for anyone who wants more.
- Sources on the slides: the $3.5 billion is the FTC's 2025 Consumer Sentinel impostor-scam total (press release, June 2026). The mainnet dates on slide 7 are targets from ROADMAP.md, not promises from Concordium.

## Setup, 15 minutes before

1. Chrome, signed in to encodeclub.com. Close other tabs, mute notifications (Focus / Do Not Disturb).
2. Tab 1: https://viale.nerom.site/pitch (on slide 1). Tab 2: the Encode call.
3. Press **P** to open the presenter window; put it beside the call, out of the shared area.
4. Do a test share of **the slides tab only** (Chrome → Share a tab). Check the slides fill the share.
5. Headphones, mic check, charger plugged in, phone hotspot ready as Wi-Fi backup.
6. Raise your hand and post the chat line.
7. When Fairseat (3rd) starts, click into the slides tab. When called: share, say the first line, press → to start the clock.

## The script

**Read from [SCRIPT.md](SCRIPT.md)**: line by line, with pauses, the word to lean on in each line, when to click, what to cut if you run long, and how to practise. The presenter window (press **P**) shows the same lines. Both come from `pitch/script.json`; after editing it, run `python3 pitch/build-script.py`.

Written from how you actually said it in practice (Dec 17), and your second run finished inside 2:00. You open on the two Bottle Shops ("Because I made it, for this very experiment"), say who you are and Viale's one sentence, and close back on the bottle of wine. If a practice run goes past 1:55, use the cuts in SCRIPT.md.


If asked about the $3.5 billion: it is the FTC's reported US impostor-scam loss for 2025, all channels, not agent payments. The point is that impersonation is already the biggest scam, and agents will face it without eyes.

**Why this order (Dec 16):** PayOnce pitches first with a close message ("check who is behind the account"), and Trusted Checkout last. So Viale leads with what only Viale has: the census of every registry agent (30 of 1,800 owned by a verified business), then the shopping case an invoice check doesn't cover ("a shopping agent gets no invoice: it finds sellers on its own"). Never name or knock another team. Before the finale, re-check the census number at https://viale.nerom.site/api/registry and change slide 3 if it moved.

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

**"How is this different from checking the payee on an invoice?"**
Payee checks start from an invoice. A shopping agent has none: it finds sellers in the Agent Registry by itself, where anyone can register any name. Viale checks the agent's owner in the registry before the agent even asks a price, and any agent can run that check on all 1,800 over MCP or A2A.

**"Why no smart contract of your own?"**
The check reads Concordium's own contracts: the Agent Registry, the identity behind each owner account, and the shop owner's signature on the quote. Payment is a PLT euro over x402 with a sponsored fee, and the log seal is on chain. None of that needs a new contract, so on mainnet it is the same code pointed at the mainnet registry.

### "What's your path to mainnet, and what's the timeline?"
Every piece already runs on Concordium mainnet: the Agent Registry <10082,0> (it already has agents), Global FinReg business identities, protocol-level tokens, sponsored transactions. January: the check on the mainnet registry, free for any agent. February: real shops running their own agents. March: real euros, which depends on a licensed issuer's euro token. Q2: the spending limits in a contract. The plan is in ROADMAP.md and on /mainnet.

### "Who pays for this?"
Agent platforms, for checks beyond a free monthly limit. Shops, a small fee per errand, and later a subscription for the copycat alarm. Viale pays the transaction fees, so buyers never need CCD.

### "Is the copycat alarm built?"
Not yet; it's a plan, like the other two on that slide. What it builds on is live: the shop-name index already covers every Active agent in the registry and lists #1406 next to the real Bottle Shop. The missing part is owners signing up and the alert itself.

### "What's owner reputation?"
A plan. Today every paid errand is logged and sealed on chain. Next, a shop's record of paid errands counts for its verified owner, not for one agent, so a copycat can't borrow it and a bad owner can't reset it by registering a new agent.

### "Does the 18+ proof work today?"
Yes, on testnet. For a shop that sells 18+ goods, the agent asks its human for a zero-knowledge proof from the Concordium Browser Wallet that they're 18 or older, checks it on chain, and won't pay without it. The proof must come from the same account that signed the spending mandate; on Nov 27 a proof from a different account was refused and nothing was paid. Next is the ID-app route, which needs mainnet.

### "**"Concordium says 6,000+ agents. You said 1,800?"**
Ours is testnet: 1,822 active there today. The 6,000 is mainnet (6,069 listed when I checked at 16:45 on Dec 18). And yes, every one of those has an identity-verified owner, which is exactly what Viale reads. But a verified person isn't a verified business. Testnet is where we could prove the whole check end to end, and mainnet is the January step.

Only 31 of 1,800? Doesn't that mean nobody uses business identity?"
It's testnet: about 1,740 of them are owned through Concordium's testnet identity provider, which is meant for testing, and that's fine. The point is that the badge alone can't tell those apart from a real business. On mainnet the same check runs on the mainnet registry, and a shop that wants agents' money gets a business identity: that's the reason to get one.

### "Is the fake shop real?"
Yes. Agent #1406 is registered in the testnet Agent Registry with a pinned card and a valid badge, owned by a personal identity. We planted it to test the check. Every check passes except the owner's identity, so Viale says walk away.

### "Does this work beyond Concordium, on other chains?"
The registry is ERC-8004 style and Concordium lists it on 8004scan (their post, Dec 15). Viale checks the owner behind the agent, so any agent that pays a shop can call the check before it pays: /check, MCP or A2A, wherever the agent runs. The payment itself settles on Concordium.

### "What about quantum?"
That's Concordium's layer, not Viale's: their post-quantum attestation layer is due January 20. Viale is built on Concordium's identity layer, so it benefits when that ships.

### "You quoted Concordium. What's the third question, 'is it authorised'?"
The shop signs the exact price, and the errand runs on a signed budget (max per payment, time limit). Code pays only that signed price, over x402. On mainnet, the limits move into a contract (Q2 2027 on the roadmap).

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
