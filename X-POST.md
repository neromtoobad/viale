# Viale on X

Account: @NeromStudio. Every claim below is live on viale.nerom.site or in this repo.
Check the handles in the composer's mention list before posting: @encodeclub, @Concordium.
Every post tags @Concordium in the body and quotes the previous Viale post (P2 quotes P1, P3 quotes P2, and so on).
Posted: P1 https://x.com/NeromStudio/status/2126028217509138679 · P2 https://x.com/NeromStudio/status/2126390605655822460 · P3 https://x.com/NeromStudio/status/2127080885417611472 · P4 https://x.com/NeromStudio/status/2127477770145964537 · P5 https://x.com/NeromStudio/status/2128020982807879926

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

## P5 · Don't trust us, check it (long post, needs X Premium; no image; quote P4)

Don't trust our posts. Check them.

Viale is an AI errand agent that only pays shops it has checked on @Concordium. The whole thing is open source.

Clone it and run npm run check:live. No keys, no wallet. It tests 18 claims against the live site and Concordium testnet, including:

→ every shop on the street is a real agent in Concordium's Agent Registry
→ the honest shops are owned by verified businesses; the copycat Bottle Shop by a personal account
→ the errand sent to the copycat paid nothing
→ every payment on record matched the price the shop signed, to the cent
→ every errand log still matches the seal it left on chain
→ before paying, code searched the whole registry, all 1,300+ agents, for another shop using the same name

18 of 18 pass. The site re-runs the check every 6 hours, so you can see when it last passed: viale.nerom.site/proof

Code: github.com/neromtoobad/viale
Video (2:53): youtu.be/TklC_JnCdUc

Built for the @encodeclub × @Concordium Trusted Agents hackathon.

(994 characters, counting each link as 23, so X Premium is needed. The timeline cuts at "Show more" after about 280 characters, and the hook, the one-line pitch and the command come before the cut. Each arrow is a checked claim in tools/check-live.ts: C1, C3, C9, C7, C8, C18. The registry had 1,330 active agents on Dec 2 (/api/namesakes). The Dec 2 run passed 18 of 18 (evidence/check-live-2026-12-02.json), and /proof re-runs it every 6 hours.)

## P6: quote of @Concordium's "One AI agent. Three separate controls." (Dec 3)

P6 posted Dec 3: https://x.com/NeromStudio/status/2128395684898578778

Quotes https://x.com/Concordium/status/2128120025957740802 (not our P5). Image: x/p6-three-controls.png (from x/p6-three-controls.html, values from the live Dec 2 errand: shop #1527, owner 4UVsGd…, wallet 3HNiUG…, €1.80). 279 characters with the link at 23.

```text
Viale's agent answers all three before it pays a shop.

→ Identity: the shop's owner holds a business identity on @Concordium
→ Key: that owner's key signs the price
→ Payments: only to the shop's registered wallet

One wrong answer: it pays nothing.

viale.nerom.site
```

X counts each → as 2 characters, so the last line was shortened to stay inside 280.

Sources: owner identity [src/errand/shop-check.ts](src/errand/shop-check.ts), signed quote and wallet match [src/errand/quote-check.ts:21](src/errand/quote-check.ts#L21), [src/pay/x402.ts:36](src/pay/x402.ts#L36).


## Q1–Q7: quotes of @Concordium posts, Dec 6–9 (scheduled, WAT)

**Status: all seven SCHEDULED on X on Dec 6 (checked in x.com/compose/post/unsent/scheduled: right times, right quoted posts, image attached).** Add each live URL here once it posts.

Each quotes a recent @Concordium post (the user's Dec 6 ask), tags @Concordium, and carries an image from x/gen/ (build.py, values from check:live Dec 6 and evidence/). Lengths are X-weighted.

### Q1 · POSTED Sun Dec 6 16:20 (moved up from 18:00) · 277 chars
https://x.com/NeromStudio/status/2129596265419997589

Quotes https://x.com/Concordium/status/2129514567361536112 (Concordium: building for the next billion machines). Image: x/gen/q1-owner.png

```text
When machines pay machines, someone has to check who's on the other side.

Before paying a shop agent, Viale's agent checks the @Concordium Agent Registry: Active? Card matches the chain? Owned by a verified business?

If not, it walks away. €0 spent.

viale.nerom.site
```

### Q2 · Mon Dec 7 10:00 · 238 chars

Quotes https://x.com/Concordium/status/2128810296101970399 (Concordium: 5 days left in the Trusted Agents hackathon). Image: x/gen/q6-checklive.png

```text
Viale is in for the @encodeclub × @Concordium Trusted Agents hackathon.

Don't take our word for it. One command re-checks 18 of our claims against the live site and testnet. No keys needed.

Today: 18 of 18 pass.

github.com/neromtoobad/viale
```

### Q3 · Mon Dec 7 18:00 · 264 chars

Quotes https://x.com/Concordium/status/2129206662573490308 (Concordium 6/7: the Agent Registry in numbers). Image: x/gen/q2-registry.png

```text
Those numbers are why one shop check isn't enough.

Before Viale's agent pays, code searches every active agent on the @Concordium testnet registry for others using the shop's name. Today: 1,495 agents.

If two different businesses claim one name, it pays neither.
```

### Q4 · Tue Dec 8 10:00 · 267 chars

Quotes https://x.com/Concordium/status/2129206661470429640 (Concordium 3/7: don't just declare a key, prove it). Image: x/gen/q4-signature.png

```text
Same rule for prices.

On Viale, a shop's quote is signed by its owner's @Concordium account key. Before paying, code checks that signature against the account's keys on chain.

Halve the price and the signature fails. The agent pays nothing.

viale.nerom.site
```

### Q5 · Tue Dec 8 18:00 · 259 chars

Quotes https://x.com/Concordium/status/2129206662238011740 (Concordium 5/7: three compromises, three outcomes). Image: x/gen/q3-refusals.png

```text
One more case: the signature is valid, but the details are wrong.

Viale's agent pays only the wallet the @Concordium registry lists for the shop, only the signed price, only before the quote expires. Anything else, code refuses.

The model can't override it.
```

### Q6 · Wed Dec 9 10:00 · 253 chars

Quotes https://x.com/Concordium/status/2128859368246616265 (Concordium poll: which part of an agent would you protect?). Image: x/gen/q5-limits.png

```text
D, plus one more: the agent's spending limits.

On Viale, a person signs the limits once from their own @Concordium account. Code checks every payment against that signature.

The model picks the shop. It never picks the amount.

viale.nerom.site
```

### Q7 · Wed Dec 9 18:00 · 245 chars

Quotes https://x.com/Concordium/status/2128463143701758185 (Concordium: Agent OS Protocol, coordination then accountability). Image: x/gen/q7-seal.png

```text
Accountability, for us, is a receipt anyone can check.

Every Viale errand ends with one @Concordium transaction holding the hash of its full log. Recompute it from the log and it matches. Today, 10 of 10 sealed logs do.

viale.nerom.site/proof
```
