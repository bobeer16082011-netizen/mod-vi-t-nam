"""Bo doc SNBT nho (du cho cac dong `give @s item[comp=value,...]` cua datapack cu)."""
import re


class P:
    def __init__(self, s):
        self.s, self.i = s, 0

    def ws(self):
        while self.i < len(self.s) and self.s[self.i] in " \t\r\n":
            self.i += 1

    def peek(self):
        self.ws()
        return self.s[self.i] if self.i < len(self.s) else ""

    def eat(self, c):
        self.ws()
        assert self.s[self.i] == c, (c, self.s[self.i:self.i + 40])
        self.i += 1

    def value(self):
        c = self.peek()
        if c == "{":
            return self.compound()
        if c == "[":
            return self.array()
        if c in "\"'":
            return self.string()
        return self.bare()

    def compound(self):
        self.eat("{")
        d = {}
        while self.peek() != "}":
            k = self.key()
            self.eat(":")
            d[k] = self.value()
            if self.peek() == ",":
                self.i += 1
        self.eat("}")
        return d

    def key(self, ns=False):
        c = self.peek()
        if c in "\"'":
            return self.string()
        m = re.compile(r"[A-Za-z0-9_.+\-:]+" if ns else r"[A-Za-z0-9_.+\-]+").match(self.s, self.i)
        self.i = m.end()
        return m.group(0)

    def array(self):
        self.eat("[")
        self.ws()
        m = re.compile(r"[BIL];").match(self.s, self.i)
        if m:
            self.i = m.end()
        out = []
        while self.peek() != "]":
            out.append(self.value())
            if self.peek() == ",":
                self.i += 1
        self.eat("]")
        return out

    def string(self):
        q = self.s[self.i]
        self.i += 1
        out = []
        while self.s[self.i] != q:
            if self.s[self.i] == "\\":
                self.i += 1
                c = self.s[self.i]
                out.append({"n": "\n", "t": "\t"}.get(c, c))
            else:
                out.append(self.s[self.i])
            self.i += 1
        self.i += 1
        return "".join(out)

    def bare(self):
        m = re.compile(r"[^,\]\}\s]+").match(self.s, self.i)
        self.i = m.end()
        t = m.group(0)
        if t == "true":
            return True
        if t == "false":
            return False
        n = re.fullmatch(r"(-?\d+(?:\.\d+)?)([bBsSlLfFdD]?)", t)
        if n:
            return float(n.group(1)) if ("." in n.group(1) or n.group(2) in "fFdD" and n.group(2)) else int(n.group(1))
        return t


def parse_give(line):
    """`give @s minecraft:x[a=...,b=...] [count]` -> (item_id, {component: value})."""
    m = re.match(r"give @s ([a-z_:0-9]+)(\[.*\])?(?: (\d+))?$", line.strip())
    assert m, line[:80]
    comps = {}
    if m.group(2):
        p = P(m.group(2))
        p.eat("[")
        while p.peek() != "]":
            k = p.key(ns=True)
            p.eat("=")
            comps[k] = p.value()
            if p.peek() == ",":
                p.i += 1
    return m.group(1), comps
