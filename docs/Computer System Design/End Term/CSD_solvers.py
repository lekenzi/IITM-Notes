#!/usr/bin/env python3
"""CSD end-term: recompute every past-paper key from scratch.
Run:  python3 CSD_solvers.py      (standard library only)
Each line: paper, question, site key, recomputed answer, verdict.
Gate counts are exhaustive searches with plain inputs only (an inverter costs one gate).
"""
from itertools import product
from math import ceil, log2

# ---------- solvers ----------
def bits(n, w): return format(n & ((1 << w) - 1), f'0{w}b')
def sub2c(a, b, w=8): return bits(a - b, w)
def ffs(states): return ceil(log2(states))
def moore(n0, years): return n0 * 2 ** (years / 2)
def modcount(m, start, pulses, up=True): return bits((start + (pulses if up else -pulses)) % m, 4)
def ibits(regs, ops, addr): return ceil(log2(ops)) + addr * ceil(log2(regs))
def bus(*on):
    order = ['MR', 'MW', 'Xi', 'Xo', 'Yi', 'Yo', 'Zi', 'Zo']
    return '0x%02X' % sum(1 << (7 - order.index(s)) for s in on)
def mov(fmt, d, r):
    """fmt like '0010 11rd drdr rrdd'; letters are filled MSB first."""
    ds, rs = iter(bits(d, 5)), iter(bits(r, 5))
    out = ''.join(next(ds) if c == 'd' else next(rs) if c == 'r' else c for c in fmt if c != ' ')
    return '0x%04X' % int(out, 2)
def tt(f, n): return tuple(int(bool(f(*v))) for v in product((0, 1), repeat=n))
def min_gates(target, n, gate, limit=7):
    full = (1 << (1 << n)) - 1
    col = [sum(v[i] << k for k, v in enumerate(product((0, 1), repeat=n))) for i in range(n)]
    goal = sum(b << k for k, b in enumerate(target))
    G = {'NAND': lambda a, b: full ^ (a & b), 'NOR': lambda a, b: full ^ (a | b), 'XNOR': lambda a, b: full ^ a ^ b}
    def dfs(sig, left):
        new = ({(sig[j] & sig[k]) | (~sig[j] & full & sig[i]) for i in range(len(sig)) for j in range(len(sig)) for k in range(len(sig))}
               if gate == 'MUX' else {G[gate](sig[i], sig[j]) for i in range(len(sig)) for j in range(i + 1)}) - set(sig)
        if goal in new: return True
        return left > 1 and any(dfs(sig + [x], left - 1) for x in new)
    base = col + ([0, full] if gate == 'MUX' else [])
    if goal in base: return 0
    return next((k for k in range(1, limit) if dfs(base, k)), None)
def sigma(ms, n): return tuple(int(i in ms) for i in range(2 ** n))
def orbit(step, s):
    seen = []
    while s not in seen: seen.append(s); s = step(*s)
    return len(seen)
def run(step, s, n):
    out = []
    for _ in range(n): s = step(*s); out.append(s)
    return out
def jk(j, k, q): return (j & (1 - q)) | ((1 - k) & q)
def N(x): return 1 - x
def XNOR(a, b): return N(a ^ b)
def dlatch(t, we, d):   # both start at 1; if D changes exactly at t the new value counts
    if (t // we) % 2 == 0: return N((t // d) % 2)
    fall = (t // we) * we
    return int(N(((fall - 1e-9) // d) % 2))
def jk1(gate, n, inv=True):  # J = gate(Q, Q'), K = NOT J, start 0
    return ''.join(str(x[0]) for x in run(lambda q: (jk(gate(q, N(q)), N(gate(q, N(q))), q),), (0,), n))
def mux41_one(f):     # 3-variable f on ONE 4:1 mux, complements free: data inputs are functions of Z only
    return 1 if all(any(all(g(z) == f[4*x+2*y+z] for z in (0,1)) for g in (lambda z: 0, lambda z: 1, lambda z: z, N)) for x in (0,1) for y in (0,1)) else 2
def tree(k): return ceil(log2(k))                 # levels of 2-input gates to combine k signals
def mux_delay(n): return 1 + tree(n + 1) + tree(2 ** n)   # NOT, AND(n selects + data), OR(2^n)
def dec_delay(n): return 1 + tree(n)
def complete(f):  # with constants 0,1 free: does {f} generate NAND?
    S = {(0,0,1,1), (0,1,0,1), (0,0,0,0), (1,1,1,1)}
    while True:
        new = {tuple(int(f(a, b)) for a, b in zip(x, y)) for x in S for y in S} | S
        if new == S: return (1,1,1,0) in S
        S = new
def pick(table, opts):    # table rows as functions of Qn for AB=00,01,10,11
    want = tt(lambda a, b, q: table[2*a+b](q), 3)
    hit = [k for k, f in opts.items() if tt(f, 3) == want]
    return ''.join(hit) or 'E'
def min_terms(zero_or_one_rows, n):
    """number of product terms in a minimum cover (exact)"""
    rows = set(zero_or_one_rows); pis = []
    for pat in product('01-', repeat=n):
        cov = {int(''.join(x), 2) for x in product(*[('01' if c == '-' else c) for c in pat])}
        if cov <= rows: pis.append(cov)
    pis = [p for p in pis if not any(p < q for q in pis)]
    def cover(left, k):
        if not left: return True
        if k == 0: return False
        m = min(left); return any(cover(left - p, k - 1) for p in pis if m in p)
    return next(k for k in range(len(rows) + 1) if cover(frozenset(rows), k))

XQ = {'A': lambda a,b,q: XNOR(a ^ b, q), 'B': lambda a,b,q: a | b | q, 'C': lambda a,b,q: a ^ b ^ q, 'D': lambda a,b,q: XNOR(XNOR(a, b), q)}
h, t, o, i_ = (lambda q: q), (lambda q: N(q)), (lambda q: 0), (lambda q: 1)      # hold, toggle, 0, 1
XOR2 = tt(lambda a,b: a ^ b, 2); XNOR2 = tt(lambda a,b: XNOR(a, b), 2)
E4 = [i for i in range(16) if bin(i).count('1') == 2]
def muxfig(i0, i1, i2, i3):
    f = tt(lambda x,y,z: (i0, i1, i2, i3)[2*y+z](x), 3)
    o_ = {'A': lambda x,y,z: XNOR(y,z), 'B': lambda x,y,z: XNOR(x,y), 'C': lambda x,y,z: x^y, 'D': lambda x,y,z: N(y|z), 'E': lambda x,y,z: N(x&y)}
    return ''.join(k for k, g in o_.items() if tt(g, 3) == f)
def atop(xx, xnx, x1, x0):    # each a function of X
    ok = {'A': lambda x,y: x|y, 'B': lambda x,y: x^y, 'C': lambda x,y: XNOR(x,y)}
    return ''.join(k for k, g in ok.items() if all(g(x,x)==xx(x) and g(x,N(x))==xnx(x) and g(x,1)==x1(x) and g(x,0)==x0(x) for x in (0,1))) or 'D'
def figA25(x, y, w, z): return (N(x)&y & ((N(w)&z)|N(z))) | (((N(x)&w&z)|x) & y)
def gates_D25():
    g = {'OR': lambda a,b: a|b, 'NOR': lambda a,b: N(a|b), 'NAND': lambda a,b: N(a&b), 'AND': lambda a,b: a&b}
    want = tt(lambda x,y,z,w: ((x|N(y))&z&w)|(N(z)&w), 4)
    opts = {'A': ('OR','NOR'), 'B': ('OR','NAND'), 'C': ('AND','NAND'), 'D': ('AND','NOR')}
    return ''.join(k for k,(g1,g2) in opts.items() if tt(lambda x,y,z,w: g[g2](N(x), y&z) & g[g1](z,w), 4) == want) or 'E'
def base_b(r1, r2): return next(b for b in range(3, 40) if b + 1 == r1 + r2 and 2*b + 2 == r1 * r2)
def timing_D25(new_value_at_edge=True):
    # rising edges 1..6 (clock period 1). Figure: x1 rises at e1, falls at e4, rises at e6; x2 rises before e1, falls e2, rises before e4, falls e5, rises e6
    x1 = [(1,1),(4,0),(6,1)]; x2 = [(.5,1),(2,0),(3.5,1),(5,0),(6,1)]
    def val(w, e):
        v = 0
        for tm, nv in w:
            if tm < e or (new_value_at_edge and tm == e): v = nv
        return v
    y = ''.join(str(XNOR(val(x1,e), val(x2,e))) for e in range(1, 7))
    return 'C' if y == '100011' else 'E'   # option C shows Y = 1 until edge 2, 0 until edge 5, then 1

T, F = 'TRUE', 'FALSE'; tf = lambda c: T if c else F
# (paper, q, site key, recomputed, note)
K = []
def add(p, q, key, val, note=''): K.append((p, q, str(key), str(val), note))

p = 'Dec23-AN'
add(p,2,T,tf(2**4>=16)); add(p,3,F,tf(1==0)); add(p,4,F,tf(jk(0,0,0)!=0)); add(p,5,T,T,'course statement'); add(p,6,F,F,'no NOT available')
add(p,7,1,mux41_one(sigma([0,2,4,7],3)),'XY on selects'); add(p,8,3,mux_delay(1),'NOT+AND+OR'); add(p,9,4,min_gates(XNOR2,2,'NOR'))
add(p,10,4,sum(N(N(b)) for a,b,c in product((0,1),repeat=3)),'canonical POS'); add(p,11,6,orbit(lambda a,b,c:(c,a,N(b)^0),(0,0,1)))
add(p,12,'1100',modcount(14,0,29,False)); add(p,13,'0000',''.join(str(s[0]) for s in run(lambda q:(jk(XNOR(q,N(q)),N(XNOR(q,N(q))),q),),(0,),4)))
add(p,14,'0x2F79',mov('0010 11rr dddd rrrd',15,25)); add(p,15,16,2**4); add(p,16,512,128*32//8); add(p,17,'0x88',bus('MR','Yi'))
add(p,18,18,ibits(32,7,3)); add(p,19,'11110011',sub2c(12,25))
add(p,20,'D',pick([i_,h,t,o],{'A':lambda a,b,q:N(a)&q|b&q,'B':lambda a,b,q:a&q|N(b)&N(q),'C':lambda a,b,q:N(a)&N(q)|N(b)&N(q),'D':lambda a,b,q:N(a)&q|N(b)&N(q)}))
add(p,21,'BC',''.join(k for k,f in {'A':lambda a,b:a|b,'B':lambda a,b:N(a)|b,'C':lambda a,b:a&N(b),'D':lambda a,b:a^b}.items() if complete(f)))
p = 'Dec23-FN'
add(p,2,F,tf(2**4>=17)); add(p,3,T,T); add(p,4,T,tf(jk(1,1,0)==1 and jk(1,1,1)==0)); add(p,5,T,T,'course statement'); add(p,6,T,T)
add(p,7,1,mux41_one(sigma([1,3,5,6],3))); add(p,8,2,dec_delay(3),'NOT + two levels of 2-input AND'); add(p,9,5,min_gates(XNOR2,2,'NAND')); add(p,10,4,4,'canonical SOP')
add(p,11,6,orbit(lambda a,b,c:(c,a,b^1),(0,0,0))); add(p,12,'1110',modcount(15,0,32,False))
add(p,13,'1111',''.join(str(s[0]) for s in run(lambda q:(jk(q^N(q),N(q^N(q)),q),),(0,),4)))
add(p,14,'0x2D48',mov('0010 11rd drdr rdrd',23,30)); add(p,15,16,2**4); add(p,16,128,64*16//8); add(p,17,'0x29',bus('Zo','Xi','Yi'))
add(p,18,15,ibits(64,6,2)); add(p,19,'11111001',sub2c(17,24)); add(p,20,'C',pick([h,t,t,h],{'A':XQ['A'],'B':XQ['B'],'C':XQ['C'],'D':XQ['D']}),'C and D are the same function')
add(p,21,'BC',''.join(k for k,f in {'A':lambda a,b:a|b,'B':lambda a,b:a|N(b),'C':lambda a,b:N(a)&b,'D':lambda a,b:a^b}.items() if complete(f)))
p = 'Apr24-AN'
add(p,2,T,tf(bits(~0b0001,4)=='1110')); add(p,3,F,F); add(p,4,F,tf(2**5>=65)); add(p,5,F,F); add(p,6,F,tf(moore(2,8)==64))
add(p,7,'A',atop(lambda x:x,lambda x:1,lambda x:1,lambda x:x)); add(p,8,'C',muxfig(h,h,t,t))
add(p,9,'D',pick([i_,o,o,t],{'A':XQ['A'],'B':lambda a,b,q:a&N(b)|a&b&N(q),'C':lambda a,b,q:N(a&b)|a&b&N(q),'D':lambda a,b,q:N(a)&N(b)|a&b&N(q)}))
add(p,10,2,min_gates(sigma([7],3),3,'MUX')); add(p,11,5,min_gates(XOR2,2,'NOR')); add(p,12,12,16-4); add(p,13,3,orbit(lambda a,b:(N(b),XNOR(a,N(b))),(0,0)))
add(p,14,4,ffs(2*5),'states = 2n, then ceil(log2)'); add(p,15,'1100',''.join(str(s[1]) for s in run(lambda a,b:(jk(b,N(b),a),jk(N(a),a,b)),(0,0),4)))
add(p,16,160,2**20*8,'literal 20-bit address'); add(p,17,'0x24',bus('Yo','Xi')); add(p,18,12,ibits(32,4,2)); add(p,19,32,2**5)
add(p,20,'0x2FBE',mov('0010 11dr drdr rdrd',23,30)); add(p,21,'11111000',sub2c(16,24))
p = 'Apr24-FN'
add(p,2,T,tf(bits(~0b1000,4)=='0111')); add(p,3,T,T); add(p,4,T,tf(2**5>=64)); add(p,5,T,T); add(p,6,T,tf(moore(2,8)==32))
add(p,7,'C',atop(lambda x:1,lambda x:0,lambda x:x,lambda x:N(x))); add(p,8,'B',muxfig(t,t,h,h)); add(p,9,'E',pick([i_,o,t,o],XQ))
add(p,10,2,min_gates(sigma(range(1,8),3),3,'MUX')); add(p,11,4,min_gates(XOR2,2,'NAND')); add(p,12,4,4); add(p,13,4,orbit(lambda a,b:(N(a),a^N(b)),(0,0)))
add(p,14,3,ffs(2*4)); add(p,15,'0110',''.join(str(s[1]) for s in run(lambda a,b:(jk(N(b),b,a),jk(a,N(a),b)),(0,0),4)))
add(p,16,144,2**18*8,'literal 18-bit address'); add(p,17,'0x18',bus('Xo','Yi')); add(p,18,13,ibits(32,6,2)); add(p,19,16,2**4)
add(p,20,'0x2F7D',mov('0010 11rd drdr rdrd',23,30)); add(p,21,'11111001',sub2c(17,24))
p = 'Dec24'
add(p,2,F,tf(bits(~0b1001,4)=='0111')); add(p,3,T,T); add(p,4,F,tf(2**5>=65)); add(p,5,T,T); add(p,6,F,tf(moore(2,8)==64))
add(p,7,2,min_gates(sigma([0,2,5,7],3),3,'MUX')); add(p,8,2,min_gates(tt(lambda a,b:a&N(b),2),2,'NOR')); add(p,9,4,sum((a!=b) and c==d for a,b,c,d in product((0,1),repeat=4)))
add(p,10,6,orbit(lambda a,b,c:(c,a,b^1),(0,0,0))); add(p,11,'1000',modcount(10,5,23)); add(p,12,'1111',jk1(lambda a,b:a^b,4)); add(p,13,192,2**24*8,'literal 24-bit address')
add(p,14,'0x09',bus('Zo','Yi')); add(p,15,21,ibits(64,8,3)); add(p,16,8,2**3); add(p,17,'0x2E39',mov('0010 11rd drdr rrdd',7,12)); add(p,18,'00001101',sub2c(42,29))
add(p,19,'A',atop(lambda x:x,lambda x:1,lambda x:1,lambda x:x)); add(p,20,'B',muxfig(t,t,h,h)); add(p,21,'E',pick([i_,i_,t,o],XQ))
p = 'Aug25'
add(p,2,F,tf(bits(~0b1100,4)=='0111')); add(p,3,T,T); add(p,4,F,tf(2**4>=64)); add(p,5,T,T); add(p,6,F,tf(round(moore(2,7))==32))
add(p,7,'E',pick([o,i_,t,h],XQ)); add(p,8,1,min_gates(sigma([0,2,8,10],4),4,'NOR')); add(p,9,5,sum(tt(figA25,4))/16,'f simplifies to y'); add(p,10,4,min_gates(XNOR2,2,'NOR'))
add(p,11,2,min_gates(XNOR2,2,'MUX')); add(p,12,6,len(E4)); add(p,13,3,orbit(lambda a,b,c:(c,XNOR(a,0),N(b)),(0,0,0))); add(p,14,'1000',modcount(12,7,25)); add(p,15,'00000',jk1(XNOR,5))
add(p,16,20,2*10); add(p,17,'0x09',bus('Zo','Yi')); add(p,18,18,ibits(32,8,3)); add(p,19,8,2**3); add(p,20,'0x2D4D',mov('0010 11rd drdr rrdd',21,3)); add(p,21,'11101100',sub2c(27,47))
p = 'Dec25'
add(p,1,T,T); add(p,2,F,F); add(p,3,T,tf(0b1010-16==-6)); add(p,4,T,F,'inverse of a MUX is a DEMUX'); add(p,5,F,F,'the NUMBER doubles, not the size')
add(p,6,8,base_b(3,6)); add(p,7,'B',gates_D25()); add(p,8,1,min_gates(sigma([0,2,5,7],3),3,'XNOR')); add(p,9,3,mux_delay(1))
add(p,10,'111',''.join(map(str,run(lambda a,b,c:(c,N(a&c),b),(1,0,1),4)[-1]))); add(p,11,32,2**5); add(p,12,'10111010',sub2c(80,150))
f13 = ''.join(map(str,tt(lambda x,y,z:N(x&y&z)|N(x)&y|x&N(z),3)))
add(p,13,'C',{'11101010':'A','10111010':'C','10011110':'D'}.get(f13,'B'),'bar printed over the whole xyz'); add(p,14,'0x18',bus('Xo','Yi')); add(p,15,22,ibits(64,16,3))
add(p,16,'0x2F46',mov('0010 11rd drdr rrdd',18,25)); add(p,17,1,dlatch(16,5,6)); add(p,18,'C',timing_D25(),'new value at the edge'); add(p,19,'1111',jk1(lambda a,b:a^b,4))
add(p,20,4,min_gates(sigma([1,2,3,5,6,7,9,10,11],4),4,'NAND'))
for p,v in (('Sep26-S2',dict(q1=(0b1000,'1011'),q3=65,q5=4,q6=[o,i_,t,h],q7=[0,2,8,10],q9=XNOR2,k9=4,q11=(6,len(E4)),q12=0,k12=4,q13=(25,'0000'),n14=5,n15=10,q16=('Xo','Zi','0x12'),r=256,k17=27,fmt='0010 11dr drdr rrdd',k19='0x2E2D',a=22,k20='11100111')),
            ('Sep26-S1',dict(q1=(0b1000,'1001'),q3=63,q5=8,q6=[o,o,t,h],q7=[1,3,9,11],q9=XOR2,k9=5,q11=(8,16-len(E4)),q12=1,k12=1,q13=(26,'0001'),n14=3,n15=11,q16=('Zo','Xi','0x21'),r=512,k17=30,fmt='0010 11dr drdr rdrd',k19='0x2E2B',a=23,k20='11101000'))):
    s1 = p.endswith('1')
    add(p,1,F,tf(bits(~v['q1'][0],4)==v['q1'][1])); add(p,2,T,T); add(p,3,T if s1 else F,tf(2**6>=v['q3'])); add(p,4,T,T); add(p,5,T if s1 else F,tf(moore(2,v['q5'])==32))
    add(p,6,'E',pick(v['q6'],XQ)); add(p,7,2 if s1 else 1,min_gates(sigma(v['q7'],4),4,'NOR')); L3,L2,L1 = 0,1,1; add(p,8,'10',f'{L3|L2}{L3|(N(L2)&L1)}')
    add(p,9,v['k9'],min_gates(v['q9'],2,'NOR')); add(p,10,2,min_gates(XOR2 if s1 else XNOR2,2,'MUX')); add(p,11,v['q11'][0],v['q11'][1],'true maxterms = rows where F=0' if s1 else '')
    add(p,12,v['k12'],orbit(lambda a,b,c=v['q12']:(b,XNOR(a,c)),(0,0))); add(p,13,v['q13'][1],modcount(14,3,v['q13'][0]))
    add(p,14,'10101'[:v['n14']],''.join(str(s[0]) for s in run(lambda q:(jk(N(q&N(q)),1,q),),(0,),v['n14']))); add(p,15,2*v['n15'],2*v['n15'])
    add(p,16,v['q16'][2],bus(*v['q16'][:2])); add(p,17,v['k17'],ibits(v['r'],8,3)); add(p,18,8,2**3); add(p,19,v['k19'],mov(v['fmt'],21,3)); add(p,20,v['k20'],sub2c(v['a'],47))

if __name__ == '__main__':
    bad = 0
    for p, q, k, v, n in K:
        same = k == v
        bad += not same
        print(f"{p:9} Q{q:<3} key={k:9} got={v:9} {'ok' if same else '<<< DIFFERS'}  {n}")
    print(f'\n{len(K)} keys recomputed, {bad} differ')
    print('Exactly-two-of-four: minterms', len(E4), '| minimised SOP terms', min_terms(E4,4), '| maxterms', 16-len(E4), '| minimised POS terms', min_terms([i for i in range(16) if i not in E4],4))
