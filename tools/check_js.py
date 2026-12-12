import re, sys, esprima, html.parser

class Scripts(html.parser.HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=False)
        self.in_script = False
        self.cur = []
        self.blocks = []
        self.attrs = {}
    def handle_starttag(self, tag, attrs):
        if tag == 'script':
            self.in_script = True
            self.cur = []
            self.attrs = dict(attrs)
    def handle_endtag(self, tag):
        if tag == 'script' and self.in_script:
            self.blocks.append((self.attrs, ''.join(self.cur)))
            self.in_script = False
    def handle_data(self, data):
        if self.in_script:
            self.cur.append(data)

def check(path):
    src = open(path, encoding='utf-8').read()
    p = Scripts(); p.feed(src)
    ok = True
    n = 0
    for attrs, body in p.blocks:
        if attrs.get('src'): 
            print(f'  [skip external] {attrs.get("src")}')
            continue
        if attrs.get('type') and 'json' in attrs['type']:
            try:
                import json; json.loads(body)
                print(f'  [json ok] {len(body)} chars')
            except Exception as e:
                ok = False; print(f'  [json FAIL] {e}')
            continue
        n += 1
        try:
            esprima.parseScript(body, tolerant=False)
            print(f'  [js ok] block {n}: {len(body)} chars')
        except Exception as e:
            ok = False
            msg = str(e)
            line = getattr(e, 'lineNumber', None)
            print(f'  [js FAIL] block {n} line {line}: {msg[:400]}')
            if line:
                lines = body.split('\n')
                for i in range(max(0, line-3), min(len(lines), line+2)):
                    print(f'    {i+1}: {lines[i][:160]}')
    return ok

if __name__ == '__main__':
    allok = True
    for f in sys.argv[1:]:
        print(f)
        allok = check(f) and allok
    print('ALL OK' if allok else 'ERRORS FOUND')
