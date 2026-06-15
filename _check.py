import re, os
with open('staticfiles/index.html', 'r', encoding='utf-8') as f:
    html = f.read()
refs = re.findall(r'(?:src|href)="([^"]+)"', html)
print('--- refs in staticfiles/index.html ---')
for r in refs:
    print(r)
print('--- asset check ---')
for r in refs:
    if r.startswith('/static/assets/'):
        path = os.path.join('staticfiles', r.replace('/static/', ''))
        exists = os.path.exists(path)
        sz = os.path.getsize(path) if exists else 0
        print('  ', r, '->', exists, sz, 'bytes')

print()
print('--- frontend/dist refs ---')
with open('frontend/dist/index.html', 'r', encoding='utf-8') as f:
    html2 = f.read()
refs2 = re.findall(r'(?:src|href)="([^"]+)"', html2)
for r in refs2:
    print(r)
