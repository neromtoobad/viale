"""The Dec 6-9 quote posts: what each quotes, when it goes out (WAT), its text and image.
Run it to print X's weighted length for each (links count 23, most non-Latin symbols 2)."""
import re

POSTS = [
    dict(id="Q1", when="Sun Dec 6 18:00", quote="2129514567361536112",
         about="Concordium: building for the next billion machines", img="q1-owner.png",
         text="""When machines pay machines, someone has to check who's on the other side.

Before paying a shop agent, Viale's agent checks the @Concordium Agent Registry: Active? Card matches the chain? Owned by a verified business?

If not, it walks away. €0 spent.

viale.nerom.site"""),
    dict(id="Q2", when="Mon Dec 7 10:00", quote="2128810296101970399",
         about="Concordium: 5 days left in the Trusted Agents hackathon", img="q6-checklive.png",
         text="""Viale is in for the @encodeclub × @Concordium Trusted Agents hackathon.

Don't take our word for it. One command re-checks 18 of our claims against the live site and testnet. No keys needed.

Today: 18 of 18 pass.

github.com/neromtoobad/viale"""),
    dict(id="Q3", when="Mon Dec 7 18:00", quote="2129206662573490308",
         about="Concordium 6/7: the Agent Registry in numbers", img="q2-registry.png",
         text="""Those numbers are why one shop check isn't enough.

Before Viale's agent pays, code searches every active agent on the @Concordium testnet registry for others using the shop's name. Today: 1,495 agents.

If two different businesses claim one name, it pays neither."""),
    dict(id="Q4", when="Tue Dec 8 10:00", quote="2129206661470429640",
         about="Concordium 3/7: don't just declare a key, prove it", img="q4-signature.png",
         text="""Same rule for prices.

On Viale, a shop's quote is signed by its owner's @Concordium account key. Before paying, code checks that signature against the account's keys on chain.

Halve the price and the signature fails. The agent pays nothing.

viale.nerom.site"""),
    dict(id="Q5", when="Tue Dec 8 18:00", quote="2129206662238011740",
         about="Concordium 5/7: three compromises, three outcomes", img="q3-refusals.png",
         text="""One more case: the signature is valid, but the details are wrong.

Viale's agent pays only the wallet the @Concordium registry lists for the shop, only the signed price, only before the quote expires. Anything else, code refuses.

The model can't override it."""),
    dict(id="Q6", when="Wed Dec 9 10:00", quote="2128859368246616265",
         about="Concordium poll: which part of an agent would you protect?", img="q5-limits.png",
         text="""D, plus one more: the agent's spending limits.

On Viale, a person signs the limits once from their own @Concordium account. Code checks every payment against that signature.

The model picks the shop. It never picks the amount.

viale.nerom.site"""),
    dict(id="Q7", when="Wed Dec 9 18:00", quote="2128463143701758185",
         about="Concordium: Agent OS Protocol, coordination then accountability", img="q7-seal.png",
         text="""Accountability, for us, is a receipt anyone can check.

Every Viale errand ends with one @Concordium transaction holding the hash of its full log. Recompute it from the log and it matches. Today, 10 of 10 sealed logs do.

viale.nerom.site/proof"""),
]

URL = re.compile(r"\b(?:https?://)?(?:[\w-]+\.)+(?:site|com|io|xyz)(?:/[\w./-]*)?")

def weight(t):
    t = URL.sub("x" * 23, t)
    light = lambda c: ord(c) <= 4351 or 8192 <= ord(c) <= 8205 or 8208 <= ord(c) <= 8223 or 8242 <= ord(c) <= 8247
    return sum(1 if light(c) else 2 for c in t)

if __name__ == "__main__":
    for p in POSTS:
        print(p["id"], p["when"], weight(p["text"]))
