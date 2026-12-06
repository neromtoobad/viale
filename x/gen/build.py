"""Builds the Dec 6-9 quote-post images (q1..q7) as HTML; render.sh turns them into PNGs.
Every number comes from the live site, check:live (Dec 6) or evidence/ in this repo."""
import pathlib

OUT = pathlib.Path(__file__).parent

CSS = """
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:1600px;height:900px;background:#F4EDE1}
body{font-family:'Geist',Arial,sans-serif;color:#2A1D13;padding:64px 88px 60px;display:flex;flex-direction:column;gap:34px}
.top{display:flex;justify-content:space-between;align-items:center}
.brand{font-weight:600;font-size:32px;letter-spacing:-0.5px}
.mono{font-family:'Geist Mono',monospace}
.tag{font-size:20px;color:#7A5B1E;letter-spacing:1.5px;text-transform:uppercase}
h1{font-size:70px;font-weight:600;letter-spacing:-1.6px;line-height:1.05}
h1 span{color:#7A5B1E}
.main{flex:1;display:flex;flex-direction:column;justify-content:center;gap:26px}
.foot{display:flex;justify-content:space-between;align-items:baseline;font-size:21px;color:#5E4B3A;gap:40px}
.card{background:#FBF6EC;border:2px solid #DCCDB4;border-radius:22px;padding:36px 38px;display:flex;flex-direction:column;gap:14px}
.card.dark{background:#2B1D12;border-color:#574129;color:#F4EDE1}
.k{font-family:'Geist Mono',monospace;font-size:19px;letter-spacing:1px;text-transform:uppercase;color:#7A5B1E}
.dark .k{color:#C9A15A}
.t{font-size:36px;font-weight:600;line-height:1.2}
.p{font-size:26px;line-height:1.38;color:#5E4B3A}
.dark .p{color:#DCCDB4}
.p b{color:#2A1D13;font-weight:600}
.dark .p b{color:#F4EDE1}
.acct{font-family:'Geist Mono',monospace;font-size:22px;color:#2A1D13;background:#EADFCC;border-radius:8px;padding:1px 9px}
.dark .acct{background:#3A2819;color:#F4EDE1}
.ok,.bad{display:inline-flex;align-self:flex-start;font-size:23px;font-weight:500;border-radius:999px;padding:7px 18px;white-space:nowrap}
.ok{background:#E4F1E8;color:#22744B}
.bad{background:#F8E4DE;color:#AE3B27}
.row2{display:grid;grid-template-columns:1fr 1fr;gap:26px}
.line{display:flex;justify-content:space-between;align-items:center;gap:18px;font-size:25px;line-height:1.35;color:#5E4B3A;padding:10px 0;border-top:1.5px solid #E5D8C2}
.line:first-of-type{border-top:0}
.y{color:#22744B;font-weight:600;white-space:nowrap}
.n{color:#AE3B27;font-weight:600;white-space:nowrap}
.big{font-size:120px;font-weight:600;letter-spacing:-4px;line-height:.95}
.arrow{font-size:40px;color:#7A5B1E;align-self:center}
"""

HEAD = """<!doctype html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Geist:wght@400;500;600&family=Geist+Mono:wght@400;500&display=swap" rel="stylesheet">
<style>{css}{extra}</style></head><body>
<div class="top"><div class="brand">Viale</div><div class="mono tag">{tag}</div></div>
<h1>{h1}</h1>
<div class="main">{body}</div>
<div class="foot"><span>{foot}</span><span class="mono">{url}</span></div>
</body></html>"""

def page(name, tag, h1, body, foot, url="viale.nerom.site", extra=""):
    (OUT / f"{name}.html").write_text(HEAD.format(css=CSS, extra=extra, tag=tag, h1=h1, body=body, foot=foot, url=url))

# Q1: quote "next billion machines" - same checks, different owner
page("q1-owner", "Live shop check · Concordium testnet",
     'Same checks. <span>Different owner.</span>',
     """<div class="row2">
  <div class="card">
    <div class="k">Agent #1527</div><div class="t">Viale Flowers</div>
    <div class="line">Active in the Agent Registry<span class="y">✓</span></div>
    <div class="line">Card hash matches the chain<span class="y">✓</span></div>
    <div class="line"><span>Owner <span class="acct">4UVsGd…</span> holds a <b>business</b> identity: Viale Street Test ApS (DK)</span><span class="y">✓</span></div>
    <div class="ok">Trade</div>
  </div>
  <div class="card">
    <div class="k">Agent #1406</div><div class="t">“The Bottle Shop”</div>
    <div class="line">Active in the Agent Registry<span class="y">✓</span></div>
    <div class="line">Card hash matches the chain<span class="y">✓</span></div>
    <div class="line"><span>Owner <span class="acct">3bV1C2…</span> holds only a <b>personal</b> identity</span><span class="n">✗</span></div>
    <div class="bad">Walk away · €0 paid</div>
  </div>
</div>""",
     "Viale's agent pays a shop agent only when a verified business owns it.")

# Q2: quote "Agent Registry in numbers" - whole-registry name search
page("q2-registry", "Namesake search · Concordium testnet · Dec 6",
     'Before every payment, <span>the whole registry.</span>',
     """<div style="display:grid;grid-template-columns:520px 1fr;gap:28px">
  <div class="card dark" style="justify-content:center">
    <div class="k">Read before paying</div>
    <div class="big">1,495</div>
    <div class="p">active agents in today's index, <b>1,090</b> Agent Cards read</div>
  </div>
  <div class="card">
    <div class="k">Who else uses the name</div><div class="t">“The Bottle Shop”</div>
    <div class="line"><span>#1526 · owner holds a <b>business</b> identity</span><span class="y">✓ can be paid</span></div>
    <div class="line"><span>#1406 · owner holds a <b>personal</b> identity</span><span class="n">✗ fails the check</span></div>
    <div class="p" style="margin-top:6px">If two different businesses passed under one name, the agent would pay neither.</div>
  </div>
</div>""",
     "The search runs in code before the payment, not in the model.")

# Q4: quote "Don't just declare a key" - signed price
page("q4-signature", "Signed quote · Concordium testnet",
     'Change the price, <span>break the signature.</span>',
     """<div style="display:grid;grid-template-columns:1fr 70px 1fr;gap:10px;align-items:stretch">
  <div class="card">
    <div class="k">Quote from the shop</div><div class="t">Small bouquet · €1.80</div>
    <div class="p">Signed by the shop's owner account <span class="acct">4UVsGd…</span></div>
    <div class="line">Checked against that account's keys on chain<span class="y">✓ verifies</span></div>
    <div class="ok">Agent may pay €1.80</div>
  </div>
  <div class="arrow">→</div>
  <div class="card">
    <div class="k">Same quote, price halved</div><div class="t">Small bouquet · €0.90</div>
    <div class="p">Same signature, one number changed</div>
    <div class="line">Checked against the same keys on chain<span class="n">✗ fails</span></div>
    <div class="bad">Agent pays nothing</div>
  </div>
</div>""",
     "The agent pays only a price the shop's owner key actually signed.")

# Q3: quote "Three compromises" - what code refuses
REF = [
    ("A quote that pays a wallet the registry doesn't list for the shop", "pay_to check"),
    ("A quote from a different shop than the one checked", "shop check"),
    ("A quote past its expiry, or one already paid", "expiry · replay"),
    ("A price that isn't on the shop's signed list", "signed list"),
    ("A payment over the person's signed limit", "limit"),
    ("A mandate with a wrong signature", "signature"),
    ("A €50 budget, over the site's cap", "cap"),
    ("The agent signing its own mandate", "self-signed"),
]
rows = "".join(f'<div class="line"><span>{a}</span><span class="n">✗ refused</span></div>' for a, _ in REF)
page("q3-refusals", "Payment guards · in code",
     'Valid signature, wrong details? <span>Refused.</span>',
     f"""<div class="card" style="padding:18px 34px">{rows}</div>""",
     "17 guard tests pass. The model can ask; it can't override them.",
     extra=".line{font-size:23px;padding:8px 0} h1{font-size:62px}")

# Q5: quote poll "which part would you protect" - signed limits
page("q5-limits", "Signed mandate · Nov 26 errand",
     'The person signs the limits. <span>Code holds the agent to them.</span>',
     """<div style="display:grid;grid-template-columns:1.25fr 1fr;gap:26px">
  <div class="card">
    <div class="k">Signed in a Concordium wallet by <span class="acct">3BLLTU…</span></div>
    <div class="t" style="font-size:28px">“Buy me a small bouquet from Viale Flowers. Pay at most €3.”</div>
    <div class="line">Max per payment<span class="mono" style="color:#2A1D13">€3</span></div>
    <div class="line">Budget<span class="mono" style="color:#2A1D13">€5</span></div>
    <div class="line">Signature checked on chain (no Viale key)<span class="y">✓</span></div>
  </div>
  <div class="card dark" style="justify-content:center">
    <div class="k">What the agent did</div>
    <div class="big" style="font-size:104px">€1.80</div>
    <div class="p">Small bouquet, paid to the shop's registered wallet. Under the €3 limit, in tx <span class="acct">d5cb6c…</span></div>
  </div>
</div>""",
     "The model picks the shop. It never picks the amount.")

# Q6: quote "5 days left" - check:live
CL = [
    ("C1", "Every shop is Active in the Agent Registry"), ("C2", "Agent Cards hash to the chain"),
    ("C3", "Honest shops: business owner; impostor: personal"), ("C4", "Live street trades / walks away"),
    ("C5", "Quotes are signed by the owner's key"), ("C6", "36 recorded txs finalized"),
    ("C7", "Each payment = its signed quote"), ("C8", "10 errand logs match their seals"),
    ("C9", "The impostor errand paid €0"), ("C10", "17 payment guard tests"),
    ("C11", "Check any registry agent"), ("C12", "The check as an MCP server"),
    ("C13", "Human-signed mandates; forgeries refused"), ("C14", "x402: 402 matches the signed quote"),
    ("C15", "Outside shops sign their price list"), ("C16", "Business proof can't be copied"),
    ("C17", "18+ proof from the Browser Wallet"), ("C18", "Whole-registry name search"),
]
cl = "".join(f'<div class="cl"><span class="ps">PASS</span><span class="id">{i}</span><span>{t}</span></div>' for i, t in CL)
page("q6-checklive", "npm run check:live · Dec 6",
     '18 claims. One command. <span>No keys.</span>',
     f"""<div class="card dark" style="padding:26px 34px"><div class="grid">{cl}</div>
<div class="mono" style="color:#C9A15A;font-size:21px;margin-top:14px">All claims pass · checked against viale.nerom.site and Concordium testnet</div></div>""",
     "Clone the repo, run one command, see every claim checked against the chain.",
     url="github.com/neromtoobad/viale",
     extra="h1{font-size:64px} .grid{display:grid;grid-template-columns:1fr 1fr;column-gap:40px;row-gap:9px}.cl{display:flex;gap:14px;font-size:21px;color:#EADFCC;line-height:1.3}.ps{font-family:'Geist Mono',monospace;color:#7FC79A;font-size:18px;padding-top:2px}.id{font-family:'Geist Mono',monospace;color:#C9A15A;width:44px;font-size:18px;padding-top:2px}")

# Q7: quote "Agent OS ... accountability" - sealed log
page("q7-seal", "Errand seal · Concordium testnet",
     'Every errand ends with <span>a receipt on chain.</span>',
     """<div style="display:grid;grid-template-columns:1fr 50px 1fr 50px 1fr;gap:8px;align-items:stretch">
  <div class="card"><div class="k">1 · The log</div><div class="t">13 steps</div>
    <div class="p">Signed limits, shop check, menu, signed quote, payment, report.</div></div>
  <div class="arrow">→</div>
  <div class="card"><div class="k">2 · The hash</div><div class="t mono" style="font-size:26px">sha256(log ‖ nonce)</div>
    <div class="p"><span class="acct">8fa927…</span></div></div>
  <div class="arrow">→</div>
  <div class="card dark"><div class="k">3 · On chain</div><div class="t">One transaction</div>
    <div class="p">Register-data tx <span class="acct">5ed0f0…</span> holds the hash</div></div>
</div>
<div class="card" style="flex-direction:row;justify-content:space-between;align-items:center;padding:24px 34px">
  <div class="p">Anyone can recompute the hash from the published log and compare it with the transaction.</div>
  <div class="ok">10 of 10 logs match</div>
</div>""",
     "If a single step in the log is edited, the hash no longer matches.",
     url="viale.nerom.site/proof")
