"""Minimal Clausewitz/Paradox script parser -> list of (key, op, value, line); value is str or nested list."""
import re, sys

TOK = re.compile(r'\s*(?:(#[^\n]*)|("(?:[^"\\]|\\.)*")|([{}])|(>=|<=|!=|==|[=<>])|([^\s{}=<>#"]+))')


def tokenize(text):
    pos = 0
    line = 1
    out = []
    n = len(text)
    while pos < n:
        m = TOK.match(text, pos)
        if not m or m.end() == pos:
            if text[pos:].strip() == '':
                break
            raise SyntaxError(f"bad char at line {line}: {text[pos:pos+20]!r}")
        seg = text[pos:m.end()]
        if m.group(1) is None:
            t = m.group(2) or m.group(3) or m.group(4) or m.group(5)
            lead = len(seg) - len(seg.lstrip())
            out.append((t, line + seg[:lead].count('\n')))
        line += seg.count('\n')
        pos = m.end()
    return out


OPS = ('=', '<', '>', '>=', '<=', '!=', '==')


def parse(text):
    toks = tokenize(text.lstrip('﻿'))
    i = 0

    def block(depth, open_line):
        nonlocal i
        items = []
        while i < len(toks):
            t, ln = toks[i]
            if t == '}':
                if depth == 0:
                    raise SyntaxError(f"unmatched }} at line {ln}")
                i += 1
                return items
            if t == '{':
                i += 1
                items.append((None, None, block(depth + 1, ln), ln))
                continue
            if i + 1 < len(toks) and toks[i + 1][0] in OPS:
                op = toks[i + 1][0]
                i += 2
                if i >= len(toks):
                    raise SyntaxError(f"eof after {t} at {ln}")
                v, vln = toks[i]
                if v == '{':
                    i += 1
                    items.append((t, op, block(depth + 1, vln), ln))
                else:
                    i += 1
                    items.append((t, op, v, ln))
            else:
                i += 1
                items.append((t, None, None, ln))
        if depth != 0:
            raise SyntaxError(f"unclosed {{ opened at line {open_line} (depth {depth})")
        return items

    return block(0, 0)


def get(items, key):
    return [v for k, o, v, l in items if k == key]


def first(items, key, default=None):
    r = get(items, key)
    return r[0] if r else default


def walk(items):
    for k, o, v, l in items:
        yield k, o, v, l
        if isinstance(v, list):
            yield from walk(v)


def parse_file(p):
    return parse(open(p, encoding='utf-8-sig', errors='replace').read())


if __name__ == '__main__':
    bad = 0
    for p in sys.argv[1:]:
        try:
            parse_file(p)
            print('OK ', p)
        except SyntaxError as e:
            bad += 1
            print('ERR', p, e)
    sys.exit(1 if bad else 0)
