"""Builds the spoken script into public/pitch.html (asides + slide times) and pitch/SCRIPT.md from pitch/script.json."""
import json, re, html
S = json.load(open('pitch/script.json'))
def spoken(l): return not (l.startswith('(') and l.endswith(')'))
def words(l): return len(re.sub(r'\*\*', '', l).split())
def to_html(l):
    if not spoken(l): return '<i>' + html.escape(l) + '</i>'
    return re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', html.escape(l, quote=False))
p = 'public/pitch.html'; h = open(p).read()
for s in S:
    a = h.index(f'<section id="{s["id"]}"'); b = h.index('</section>', a)
    sec = h[a:b]
    sec = re.sub(r'data-t="\d+"', f'data-t="{s["t"]}"', sec, count=1)
    sec = re.sub(r'<aside>.*?</aside>', '<aside>' + '<br>'.join(to_html(l) for l in s['lines']) + '</aside>', sec, flags=re.S)
    h = h[:a] + sec + h[b:]
open(p, 'w').write(h)
total = sum(words(l) for s in S for l in s['lines'] if spoken(l))
secs = sum(s['t'] for s in S)
fmt = lambda x: f'{x//60}:{x%60:02d}'
out = [f'# Viale: the pitch, line by line\n',
 f'{total} spoken words, planned for {fmt(secs)} with the pauses. The hard limit is 2:00.\n',
 'How to read it:',
 '- Each line is one breath. Say it, breathe, say the next.',
 '- **Bold** is the one word per slide to lean on. A little slower, not louder.',
 '- *(pause)* means stop for a second and look at the camera.',
 '- **→ click** means go to the next slide as you finish the line.',
 '- These are suggestions, not lines to recite. Learn the first slide and the last slide; for the rest, know the point of each slide and say it your way.\n',
 '---\n']
cum = 0
for i, s in enumerate(S, 1):
    cum += s['t']
    out.append(f'## {i} · {s["title"]}  (leave by {fmt(cum)})\n')
    out.append(f'> {s["note"]}\n')
    for l in s['lines']:
        out.append(f'*{l}*\n' if not spoken(l) else l + '\n')
    out.append('**→ click**\n' if i < len(S) else '*(stop. smile. wait for the questions.)*\n')
    out.append('---\n')
out.append(open('pitch/script-notes.md').read())
open('pitch/SCRIPT.md', 'w').write('\n'.join(out))
for s in S: print(s['id'], s['t'], sum(words(l) for l in s['lines'] if spoken(l)))
print('total words', total, 'planned', fmt(secs))
