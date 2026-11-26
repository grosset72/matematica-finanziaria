import re, sys

p = sys.argv[1]
x = open(p, encoding='utf-8', newline='').read()

def fix(m):
    t = m.group(1)
    # regime + capital letter
    t, n = re.subn(r'[cC]alcolare il tasso forward', 'Calcolare, in regime di capitalizzazione composta, il tasso forward', t)
    assert n == 1, t[:200]
    # close the parenthesis
    t, n = re.subn(r'\(ovvero calcolare (f\(\d,\d\))\.', r'(ovvero calcolare \1).', t)
    assert n == 1
    t = t.replace('approssimando 2 cifre decimali', 'approssimando a due cifre decimali')
    # empty middle column, empty caption
    t = re.sub(r'<th scope="col">[\s ]*</th>\s*', '', t)
    t = re.sub(r'<td>[\s ]*</td>\s*', '', t)
    t = re.sub(r'<caption>[\s ]*</caption>\s*', '', t)
    t = t.replace('<table><caption', '<table>\n<caption')
    # empty paragraphs and trailing breaks
    t = re.sub(r'<p><br>\s*</p>', '', t)
    t = re.sub(r'(<br>)?(<p></p>\s*)+', '', t)
    t = re.sub(r'<br>\s*$', '', t)
    return '<![CDATA[' + t + ']]>'

x2, n = re.subn(r'<!\[CDATA\[(.*?)\]\]>', fix, x, flags=re.S)
assert n == 10, n
open(p, 'w', encoding='utf-8', newline='').write(x2)
print('fixed', n)
