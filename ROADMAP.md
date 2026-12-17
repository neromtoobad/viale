# Viale after the hackathon: the plan to mainnet

Viale works end to end on Concordium testnet today (18 of 18 claims pass, [/proof](https://viale.nerom.site/proof)). This is the plan for taking it to mainnet and real users. **Nothing below is built yet** unless it says so. The dates are targets, and each phase says what it depends on.

## Where it stands (December 2026)

| Part | Today, on testnet | What changes for mainnet |
|---|---|---|
| The check (registry, business owner, legal-name proof) | Live, public over `/check`, REST, MCP and A2A | The registry contract, node and network id are constants in code ([src/registry/mcp.ts](src/registry/mcp.ts), [src/chain/chain.ts](src/chain/chain.ts)) |
| Registry census | Live recount every 6 hours on [/registry](https://viale.nerom.site/registry) | Run the same count on the mainnet registry `<10082,0>` |
| Shops | Two shops of our own (Viale holds their keys) plus shops opened from an owner's wallet through [/open](https://viale.nerom.site/open) | Shops run their own endpoints with their own keys |
| Money | EUDemo, a test euro, paid over x402 with sponsored fees | A euro token from a licensed issuer, on mainnet |
| Spending limits | Signed by the human in their wallet, enforced in Viale's code | Enforced by a contract, so the server can't overspend |
| 18+ goods | Works through the Browser Wallet; the ID-app route is written but couldn't run on testnet | The ID app is a mainnet app, so that route should work there |

## Phase 1, January 2027: the check on mainnet

The check is the part any agent can use today, so it goes first.

- Make the network a setting instead of constants: registry contract, node, network id and token. Run testnet and mainnet side by side.
- Point `check_agent`, `/api/check` and the registry census at the mainnet registry `<10082,0>`, which already has agents in it.
- Publish the first mainnet census on [/registry](https://viale.nerom.site/registry): how many mainnet agents are owned by a verified business.
- Register Viale's own check agent in the mainnet registry, so other agents can find it there.
- Add mainnet claims to `npm run check:live`, and an uptime monitor.

**Done when** an agent we don't run calls the check on a mainnet agent and gets a verdict.

## Phase 2, February 2027: real shops

- Get a mainnet business identity for Nerom Studio from Global FinReg, the same flow we used on testnet.
- Ship a small shop kit (a Docker image or npm package) that serves a shop's menu and signed quotes from the owner's own server and key. Viale becomes the directory and the errand agent, and holds no shop keys.
- Sign up 3 to 5 pilot shops: real businesses that register their agent from their own wallet through `/open`.

**Done when** one real business, not us, sells one thing to one buyer through an errand.

## Phase 3, March 2027: real euros

- Pay in a euro token on mainnet from a licensed issuer. Each shop with a business identity gets onto the token's allow-list and is paid at its own account, so no separate till.
- Keep sponsored transactions, so buyers never need CCD.
- Add refunds: a shop can send a payment back, and the errand log records it.

**Depends on** an issuer whose euro token can be used by these shops. If none is ready by March, this phase waits for it and the check keeps running.

**Done when** the first mainnet errand is paid in euros and its log is sealed on chain.

## Phase 4, Q2 2027: limits on chain

- A contract holds the agent's budget and pays only inside the human's signed mandate: total budget, per-item cap, shop list, expiry. Viale's server can ask it to pay, but can't make it overspend.
- Get the contract reviewed before it holds real money.
- Switch on the ID-app route for 18+ goods (Verify & Access).

**Done when** a test shows the server key can't move more than the signed budget.

## Then: built on the same check (not built yet, not dated)

These come after the four phases and reuse the owner check. They are plans, not features of the hackathon entry.

- **Copycat alarm, for shops.** When an agent registers with a shop's name, the real owner hears about it the same minute. The piece it builds on already runs: Viale's shop-name index covers every Active agent and lists the planted impostor #1406 next to the real Bottle Shop #1526. Missing: owners subscribing, and the alert itself.
- **18+ through the ID app.** The 18+ proof itself is built: on testnet the agent asks for a zero-knowledge proof from the Concordium Browser Wallet and refuses to pay without it (claim C17). What comes next is the ID-app route (Verify & Access), so people without a browser wallet can prove it too. It is written but needs mainnet, where the ID app runs.
- **Owner reputation.** A shop's record of paid errands counts for its verified owner, not for one agent. A copycat can't borrow it, and an owner can't shed a bad record by registering a new agent.
- **A one-line check.** A small wrapper for x402 payments, so any agent framework runs the owner check before it pays. Today the check is reachable over /check, MCP and A2A; this packages it for the payment step.

## Who pays

- **Agent platforms:** the check stays free up to a monthly limit, then a paid tier.
- **Shops:** a small fee per errand, set with the pilot shops, and a subscription for the copycat alarm.
- **Viale pays** transaction fees through sponsored transactions, so buyers need no CCD.

The running costs are hosting, transaction fees and model calls (Claude, for the errand agent).

## What would help from Concordium

- Introductions to Global FinReg for the pilot shops' business identities.
- Access to a mainnet euro token, and its allow-list rules for shops.
- An owner-identity field in the Registry MCP's results, so an agent doesn't need a separate node read to see who owns an agent.

## Risks

- **No euro token open to shops by March.** Phases 1, 2 and 4 don't need one. Phase 3 waits.
- **Few businesses register agents.** On testnet, about 30 of 1,800 active agents had a business owner on Dec 16. Viale brings shops in through `/open`, and the check is useful to every agent either way.
- **One business identity provider.** Today only Global FinReg issues business identities. The check reads the provider from the chain, so it can take more providers when they exist.
