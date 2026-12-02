# Viale: Encode final submission

Text for the "Checkpoint 2/2: Final Submissions" form on the Encode dashboard (my-programmes/concordium-trusted-agents-hackathon → Submit Now). One section per form field, in the form's order. Paste each block as it is. Every claim here is also in the [README](README.md) and checked by `npm run check:live` (18 of 18 passed on Dec 2: [evidence/check-live-2026-12-02.json](evidence/check-live-2026-12-02.json)).

**Deadline:** Wed Dec 9, 23:59 UTC (the form shows Thu Dec 10, 12:59 AM Lagos time).

## Before you press Submit Checkpoint

- [x] Demo video uploaded (YouTube) and its link pasted in "Link to Demo Video"
- [x] README line 7 updated with the video link
- [x] "Project Description" replaced: the one there now is the Checkpoint 1 idea text, which promises things we didn't build (consent in the ID app, an animated street)
- [ ] Project image uploaded: [x/p1-street.png](x/p1-street.png)
- [x] All eight component boxes ticked
- [x] `npm run check:live` run once more on the day: all PASS (Dec 2, 18 of 18)
- [ ] viale.nerom.site up (Railway), and it stays up through judging on Dec 10–11

---

## Project Name

```text
Viale
```

## Project Description (replace the Checkpoint 1 text)

```text
Viale: an AI errand agent that checks every shop on Concordium before it pays.

Every shop on the street is an agent in Concordium's Agent Registry. The errand agent (Claude) trades only with shops whose owner holds a verified business identity and proves its legal name, walks away from copycats, pays exactly the price the shop's owner signed, in test euros over x402 with sponsored fees, and seals the whole errand log on chain. The same shop check is open to any agent over MCP and A2A.

Live on testnet: https://viale.nerom.site
```

## Project Image

Upload [x/p1-street.png](x/p1-street.png): the street at dusk, with two shops marked "Business ID · Trade" and the copycat Bottle Shop marked "Personal ID · Walk away".

## Project Challenges & Tracks

Already linked: "Make your Agents Accountable with Concordium". Nothing to change.

## Submission Details (required)

Form prompt: "Describe what you built, how it works and how it uses Concordium. Include anything the judges need to run or understand your demo."

```text
Viale is a street of shops where an AI errand agent checks every shop on Concordium before it pays.

THE PROBLEM
An agent that spends money for you has to decide who to pay. A name proves nothing: anyone can register an agent called "The Bottle Shop". A Verified by Concordium badge proves the agent's card hasn't changed, not who owns it. On Nov 27, only 29 of the 1,254 active agents in the testnet registry were owned by an account with a business identity. And an agent that sets its own payment amounts can overpay: our first errand did.

HOW AN ERRAND WORKS
You tell the agent (Claude, claude-opus-5-5) what to buy, for example "a small bouquet from Viale Flowers", and sign its limits with your Concordium account in a browser wallet: budget, per-payment cap, expiry, and optionally which shops. Without a wallet, Viale's demo account signs, and the page says so. Then:

1. Find: the agent looks up shops in Concordium's Agent Registry (CIS-8004) through the hosted Registry MCP.
2. Check: each shop must be an Active agent with a valid Verified by Concordium badge, owned by an account with a Global FinReg business identity, and its owner must prove which business it is with a zero-knowledge presentation of its legal name from that identity (ours: Viale Street Test ApS, Denmark). The street has a planted copy of "The Bottle Shop" with a valid badge but a personal-identity owner: the agent walks away before any money moves. Before it pays, code searches the whole registry (all 1,300+ active agents' cards) for other agents using the shop's name, pays none until all of them are checked, and pays neither if two different businesses pass.
3. Quote: the shop signs the price with its owner's Concordium account key; the agent checks the signature against the owner's keys on chain. The model never picks the amount: pay_shop takes only a quote id.
4. Pay: the agent buys over HTTP x402. The shop answers 402; code checks the requirements match the signed quote and the shop's registered agent wallet, then pays exactly that price in EUDemo (a Protocol-Level Token). Viale's facilitator pays the fee as a sponsored transaction, so the agent holds no CCD.
5. Seal: sha256 of the full errand log plus a random nonce goes on chain with register-data. Anyone can re-check a log against its seal at viale.nerom.site/verify.

Code, not the model, makes every decision that moves money. It refuses an unsigned or forged mandate, going over budget or the per-payment cap, an expired mandate, an unchecked shop, a different wallet, and a second payment for one quote. For shops that sell 18+ goods, the agent asks its human for a zero-knowledge 18+ proof from the Concordium Browser Wallet and refuses to pay without one.

The check also works on its own. viale.nerom.site/check runs it on any of the ~1,330 agents in the testnet registry, and other agents can call it before they pay, over MCP (check_agent at viale.nerom.site/mcp) or A2A. Any business can open its own shop on the street from its own wallet at viale.nerom.site/open.

TRY IT (no wallet or sign-in needed)
- Open https://viale.nerom.site and click "Small bouquet": a real errand on testnet, step by step, with an explorer link for the payment and the seal. The street runs one errand at a time, 6 an hour. Optional: "Connect wallet" to sign the limits yourself.
- https://viale.nerom.site/check/1010 is another team's agent: badge valid, personal owner, so Walk away. /check/600 has a business owner: Trade.
- https://viale.nerom.site/errands lists every errand with its receipt; "Verify this log on chain" recomputes the seal.
- https://viale.nerom.site/proof, or "npm ci && npm run check:live" in the repo, checks 18 claims against the live site and testnet. All passed on Dec 2.
- JUDGES.md in the repo is the same walkthrough with more detail; the README has a claims table with file:line for each claim.

CONCORDIUM COMPONENTS
Agent Registry (CIS-8004) and the hosted Registry MCP (register, pin cards, set agent wallets, search, list), Verified by Concordium badge (checked on every errand), Concordium ID (the shop owner's Global FinReg business identity was made in code; every shop owner's identity provider is read on chain; web3 ID verifiable presentations prove the business name and 18+), x402 over HTTP with @x402/concordium, the EUDemo Protocol-Level Token, sponsored transactions, account message signing (mandates, quotes, price lists), register-data (log seals), the Concordium Browser Wallet API, and an A2A agent card.

HONEST LIMITS
Testnet only. Viale's server holds the keys for the agent and for its own shops. The shops are paid at a till account with a personal identity, because EUDemo's allow-list doesn't take business accounts; every verdict and receipt says so. The Verify and Access route for 18+ is written, but the App Store ID app (a mainnet app) could not connect to a testnet request, so 18+ runs through the browser wallet; we told Concordium in feedback.md. Spending limits are enforced by Viale's code, not yet by a contract. The README's "Trust model" and "Not built yet" sections list all of this.

ON X (@NeromStudio, a five-post thread, each post quoting the one before)
1. Launch, Nov 26: https://x.com/NeromStudio/status/2126028217509138679
2. The copycat Bottle Shop, Nov 27: https://x.com/NeromStudio/status/2126390605655822460
3. The model never picks the amount, Nov 29: https://x.com/NeromStudio/status/2127080885417611472
4. Every errand sealed on chain, Nov 30: https://x.com/NeromStudio/status/2127477770145964537
5. Open source, check our 18 claims yourself, Dec 2: https://x.com/NeromStudio/status/2128020982807879926

Built during the event (first commit Nov 17) with Claude Code. Solo: Nerom Studio.
```

## Link to Code (required)

```text
https://github.com/neromtoobad/viale
```

Access instructions: leave empty (the repo is public).

## Link to Demo Video (required)

```text
https://youtu.be/TklC_JnCdUc
```

## Testnet link (required)

The errand agent's account: every errand payment it has made is on this page.

```text
https://ccdexplorer.io/testnet/account/3bfc6N7NivEQmvyMWeei1eBYv4mD21FzKfLA5nAtjhuWXHNwhZ
```

Access instructions field (optional, but it gives judges the rest):

```text
Errand agent account above. Agent Registry <12802,0>: https://ccdexplorer.io/testnet/instance/12802/0 (shops #1526 The Bottle Shop, #1527 Viale Flowers, impostor #1406). Register #1527: https://ccdexplorer.io/testnet/transaction/d9c24c8a7a1f8de4437f8fa3f8b34c9d3e03d8ee737cbd130b13d06b46368250 . A €1.80 errand, payment: https://ccdexplorer.io/testnet/transaction/bd9b81c27a7f1717b389ac79cfd521d97866e4dff13ec35f74b900b3c355061c and its log seal: https://ccdexplorer.io/testnet/transaction/4492d548df44f54c57a802f1c24a907da1ceb6ebd9b2a75dc47cf248d6e60419 . Every transaction we rely on is listed in the README.
```

## Which Concordium components does your project use? (required)

Tick all eight:

- [x] Concordium ID / Verify and Access (business identity made in code, owner identity read on chain, ZK business-name and 18+ proofs)
- [x] Agent Registry & Verified by Concordium badge
- [x] x402 payments
- [x] Protocol-Level Tokens (EUDemo)
- [x] Sponsored transactions
- [x] Agent Registry MCP server
- [x] A2A (Viale's check is an A2A agent: `/.well-known/agent-card.json` and `/a2a`)
- [x] Other

If "Other" opens a text box:

```text
Account message signing (human-signed mandates, owner-signed quotes and price lists, all verified against keys on chain), register-data for errand log seals, web3 ID verifiable presentations, Concordium Browser Wallet API.
```

## Your path to mainnet (required)

Form prompt: "Explain how your project would move from testnet to production: what is left to build, who would use it, and how."

```text
WHO USES IT
- Agent builders and platforms whose agents pay other agents: they call Viale's check (MCP check_agent or A2A) before paying, to learn whether a verified business stands behind the agent they're about to pay. This works today, on any agent in the registry.
- Businesses that want to sell to AI agents: they register their shop agent with a business identity, sign their own prices, and get paid in euros by agents that can check them.
- People who hand errands to an agent: they sign the limits once, and code keeps the agent inside them.

WHAT CHANGES FOR MAINNET (each step uses something Concordium already runs on mainnet)
1. Registry and identity: switch to the mainnet Agent Registry <10082,0> and the mainnet Global FinReg identity provider. The checks themselves don't change; today the registry contract, node, network id and payment token are set in code, so this is configuration plus a redeploy.
2. A regulated euro: pay in a mainnet euro PLT. A shop with a business identity then takes payment at its own allow-listed account, so the separate till (a personal account, needed on testnet because EUDemo's allow-list doesn't take business accounts) goes away.
3. Shops run their own agents: /open already lets an owner register from their own wallet and sign their own price list without Viale ever holding their key. Next, the owner hosts the shop's menu, quote and buy endpoints and sets their own wallet; Viale becomes a directory plus the errand agent.
4. Limits on chain: the human already signs the mandate (budget, cap, shop list, expiry). Next, the agent's account is held by a contract, or Concordium's protocol-level locks when they reach mainnet, so the signed limits hold even if Viale's server is compromised.
5. 18+ on mainnet: the browser-wallet proof needs only the mainnet network id. The Verify and Access route we wrote targets the ID app, which is a mainnet app, so it should work there for people without a browser wallet.
6. Keys: split the shop signing keys and the facilitator off the errand server, so each party holds its own.

HOW IT PAYS FOR ITSELF
Shops pay a small fee per errand; agent platforms pay for checks beyond a free tier. Viale keeps paying network fees through sponsored transactions, so buyers never need CCD.

The README's "Path to production" section and viale.nerom.site/mainnet have the same plan with links to the code that changes.
```

## Link to Presentation (optional)

Leave empty unless we make a deck.

## Live Demo Link (optional)

```text
https://viale.nerom.site
```

Access instructions: leave empty (no sign-in needed).
