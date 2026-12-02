# Viale on X

Account: @NeromStudio. Every claim below is live on viale.nerom.site or in this repo.
Check the handles in the composer's mention list before posting: @encodeclub, @Concordium.
Every post tags @Concordium in the body and quotes the previous Viale post (P2 quotes P1, P3 quotes P2, and so on).
Posted: P1 https://x.com/NeromStudio/status/2126028217509138679 · P2 https://x.com/NeromStudio/status/2126390605655822460 · P3 https://x.com/NeromStudio/status/2127080885417611472

## P1 · Launch (image: x/p1-street.png)

We built a street where an AI agent does your shopping, and checks every shop before it pays.

Viale, for the @encodeclub × @Concordium Trusted Agents hackathon:

→ every shop is an agent in Concordium's Agent Registry
→ the agent walks away from any shop whose owner isn't a verified business
→ it pays exactly the price the shop signed, nothing more
→ it seals the whole errand log on chain

Live on testnet, with test euros: viale.nerom.site

Alt text: Viale's street page. Three shops at dusk: The Bottle Shop marked "Business ID · Trade", a run-down copy also called The Bottle Shop marked "Personal ID · Walk away", and Viale Flowers marked "Business ID · Trade".

## P2 · The fake shop (image: x/p2-two-bottle-shops.png)

Two shops on our street are called The Bottle Shop. Same name, same menu. One is about 20% cheaper.

The cheap one is owned by a personal account, not a business. Viale's agent reads that from Concordium's identity layer and walks away before any money moves.

Anyone can copy a name. Nobody can copy a verified business identity.

Alt text: Two shopfronts both signed "The Bottle Shop". The tidy one is marked "Business ID · Trade"; the run-down one is marked "Personal ID · Walk away".

## P3 · The model never picks the amount (image: x/p3-steps.png; quote P2)

The AI agent never decides how much to pay.

On Viale, the shop signs a price quote with its owner's @Concordium account key. Code checks that signature against the keys on chain, checks the quote names the shop's registered till, then pays exactly that price.

If the model asks to pay €3 for a €1.80 bouquet, code refuses.

Live on testnet: viale.nerom.site

Alt text: A live errand on Viale, step by step: limits signed, shop found in Concordium's Agent Registry, six checks passed (including a zero-knowledge proof of the owner's business name), signed quote for a small bouquet at €1.80, paid €1.80 over x402 to the shop's registered till. Receipt on the right with the payment and the log seal on chain.

## P4 · Proof, not screenshots (no image; quote P3; SCHEDULED Mon Nov 30 20:00 Lagos)

Every Viale errand ends with one @Concordium transaction: the hash of its full log.

Edit one line of the log later and the hash stops matching.

The errand from the last post:

Paid: https://ccdexplorer.io/testnet/transaction/bd9b81c27a7f1717b389ac79cfd521d97866e4dff13ec35f74b900b3c355061c
Seal: https://ccdexplorer.io/testnet/transaction/4492d548df44f54c57a802f1c24a907da1ceb6ebd9b2a75dc47cf248d6e60419

Live on testnet: viale.nerom.site

(279 of 280 characters, so nothing hides behind "Show more". Same errand as the P3 image: evidence/errand-bouquet-business-proof-2026-11-27.json.)

## P5 · Don't trust us, check it (no image; quote P4)

Don't trust our posts. Check them.

Viale is open source. One command, no keys or wallet, tests 18 claims against @Concordium testnet: signed prices, verified business owners, the sealed errand logs.

18 of 18 pass.

Code: github.com/neromtoobad/viale
Video: youtu.be/TklC_JnCdUc

(277 of 280 characters, counting each link as 23. The live link is left out because the quoted P4 already shows it. "One command" = `npm run check:live` (README line 29): the price signatures are C5, the business owners C16, the seals C8. The Dec 2 run passed 18 of 18: evidence/check-live-2026-12-02.json, and the live /proof page re-runs it every 6 hours. A quote post shows P4 instead of a link card.)
