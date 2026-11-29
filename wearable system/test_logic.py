"""Reproduces the checks of Reports I and II (240 + 96). Run:  python test_logic.py"""
import os, sys
from itertools import product
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from logic import *


def module_1_2():
    n = 0
    for v, h, o, t in product((0, 1), repeat=4):
        assert warning(v, h, o, t) == int(v and (h or o or t)); n += 1
        c = priority_code(h, o, t)
        assert c == (2 if o else 1 if h else 3 if t else 0); n += 1
        assert sum(decoder(c, v)) == v; n += 1
    for s in range(4):
        for d in product((0, 1), repeat=4):
            assert mux4(s, d) == d[s]; n += 1
    for a, b in product(range(8), repeat=2):
        sm, co = add3(a, b)
        assert sm + (co << 3) == a + b; n += 1
        assert sub3(a, b) == (a - b) % 8; n += 1
    return n


def module_3_4():
    n = 0
    for q, cnt, v, a, ack, rst in product(range(2), range(4), range(2), range(2), range(2), range(2)):
        if a and not v:            # A requires V -> illegal combination
            continue
        m = Monitor(); m.q, m.count = q, cnt
        o = m.step(135 if a else 80, 97, 36.8, v, ack, rst)
        e = a & (1 - q)
        d0 = (cnt & 1) ^ e; d1 = (cnt >> 1) ^ (e & (cnt & 1))
        assert o["Q"] == (0 if rst else int(a | (q & (1 - ack))))
        assert o["count"] == (0 if rst else 2 * d1 + d0)
        assert o["S"] == ("00" if rst else f"{v}{a}")
        n += 1
    return n


if __name__ == "__main__":
    print(module_1_2(), "checks passed for Modules 1-2 (Report I)")
    print(module_3_4(), "legal state/input combinations passed for Modules 3-4 (Report II)")
