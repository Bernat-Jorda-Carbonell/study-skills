import re, subprocess, glob, html, json, sys, os
# usage: python3 build_page.py <questions_dir> <out_dir> "<page title>"
QDIR, OUT, TITLE = sys.argv[1], sys.argv[2], sys.argv[3]
HERE = os.path.dirname(os.path.abspath(__file__))

files = sorted(glob.glob(os.path.join(QDIR, 'q*.md')))
parts = []
for f in files:
    t = open(f).read()
    # drop writer notes (heading or plain line) to end of file
    t = re.split(r'\n(?:#+\s*)?WRITER NOTES[^\n]*\n', t)[0]
    parts.append(t)
md = '\n\n'.join(parts)

# latex fences -> display math
md = re.sub(r'```latex\n(.*?)\n```', lambda m: '\n$$\n' + m.group(1).strip() + '\n$$\n', md, flags=re.S)
# drop horizontal-rule separators
md = re.sub(r'\n---\s*\n', '\n\n', md)

out = subprocess.run(['pandoc', '-f', 'markdown+tex_math_dollars-tex_math_single_backslash', '-t', 'html5', '--katex'],
                     input=md, capture_output=True, text=True, check=True).stdout

# colour fold-outs by their label
def cls(m):
    lab = m.group(1).lower()
    c = 'hint' if 'hint' in lab else 'sol' if ('solution' in lab or 'answer' in lab or 'marking' in lab) else 'bg'
    return f'<details class="{c}"><summary>{m.group(1)}'
out = re.sub(r'<details>\s*<summary>([^<]*)', cls, out)

# split on question headings, wrap each question in a section
chunks = re.split(r'(<h3[^>]*>)', out)
pre = chunks[0]
qs = []
for i in range(1, len(chunks), 2):
    body = chunks[i] + chunks[i+1]
    m = re.search(r'<h3[^>]*>\s*Q(\d+)\s*·\s*(.*?)</h3>', body, re.S)
    n = int(m.group(1)); title = re.sub('<[^>]+>', '', m.group(2)).strip()
    body = re.sub(r'<h3[^>]*>.*?</h3>', '', body, count=1, flags=re.S)
    qs.append((n, title, body))
nums = [q[0] for q in qs]
assert nums == list(range(1, len(nums) + 1)), nums[:5]

N = len(qs)
def band(n):
    lo = (n - 1) // 25 * 25 + 1
    return f'q{lo}-{min(lo + 24, N)}'
nav = ''.join(f'<a href="#{b}">{b[1:].replace("-", "–")}</a>' for b in dict.fromkeys(band(n) for n in nums))

secs = []
cur = None
for n, title, body in qs:
    b = band(n)
    if b != cur:
        if cur: secs.append('</div>')
        lo, hi = b[1:].split('-')
        secs.append(f'<h2 id="{b}">Questions {lo}–{hi}</h2><div class="band">')
        cur = b
    secs.append(f'<article class="q" id="q{n}"><header><span class="num">Q{n}</span><h3>{title}</h3>'
                f'<label class="done"><input type="checkbox" data-q="{n}"> Done</label></header>{body}</article>')
secs.append('</div>')

# pre-render math with katex (node)
pat = re.compile(r'<span class="math (inline|display)">(.*?)</span>', re.S)
found = pat.findall(out)
items = [[html.unescape(t).strip().removeprefix('\\[').removesuffix('\\]').removeprefix('\\(').removesuffix('\\)'), k == 'display'] for k, t in found]
rendered = json.loads(subprocess.run(['node', os.path.join(HERE, 'render_math.js')], input=json.dumps(items), capture_output=True, text=True, check=True).stdout)
it = iter(rendered)
tpl = open(os.path.join(HERE, 'page_template.html')).read()
allq = pat.sub(lambda m: next(it), '\n'.join(secs))
page = tpl.replace('%%QUESTIONS%%', allq).replace('%%COUNT%%', str(len(qs))).replace('%%TITLE%%', TITLE).replace('%%NAV%%', nav)
os.makedirs(OUT, exist_ok=True)
open(os.path.join(OUT, 'index.html'), 'w').write(page)
print(len(qs), 'questions', len(page) // 1024, 'KB')
