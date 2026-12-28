# Cuts the movable switches out of game/aircraft/cabin.part, so that the game can turn and pull the real modelled parts.
# Writes cabin_body.part (everything else) and cabin_moving.part (one surface per piece, in the order of PIECES).
import zlib, struct, sys, numpy as np
D = 'game/aircraft/'; P0 = [ # name, places of the loose shells that belong to it: right, up, forward (metres, panel axes)
 ('alt', [(-.4206, -.2060, -.0059)]), ('bat', [(-.4053, -.2058, -.0057)]), ('avi', [(-.3250, -.2397, .0033)]), ('lowv', [(-.3646, -.1583, .0075)]), ('pitot', [(-.2050, -.2356, -.0054)]), ('nav', [(-.1790, -.2355, -.0054)]), ('beacon', [(-.1532, -.2355, -.0056)]), ('strobe', [(-.1282, -.2354, -.0054)]), ('taxi', [(-.1532, -.1880, -.0055)]), ('land', [(-.1282, -.1879, -.0054)]),
 ('carb', [(-.0830, -.2065, .0197), (-.0831, -.2065, -.0528)]), ('dim', [(-.0350, -.2638, .0122), (-.0350, -.2638, .0041)]), ('thr', [(.0007, -.2065, .0575)]), ('mix', [(.0909, -.2065, .0648)]), ('brake', [(-.2491, -.2994, -.0946)]), ('trimw', [(-.0719, -.4369, .0166)]), ('trimi', [(-.0668, -.4371, .0299)]), ('oldfuel', [(.0011, -.6231, .1215), (.0011, -.6421, .1215)])]
b = open(D + 'cabin.part', 'rb').read(); d = zlib.decompress(b[4:]); o = 4; k = struct.unpack('<I', d[:4])[0]; body = []; got = {n: [] for n, _ in P0}
for s in range(k):
    t, v, x = struct.unpack('<III', d[o:o + 12]); o += 12; P = np.frombuffer(d, '<f4', v * 3, o).reshape(-1, 3); o += v * 12; N = np.frombuffer(d, '<f4', v * 3, o).reshape(-1, 3); o += v * 12; U = np.frombuffer(d, '<f4', v * 2, o).reshape(-1, 2); o += v * 8; I = np.frombuffer(d, '<i4', x, o).reshape(-1, 3); o += x * 4
    _, w = np.unique(np.round(P * 20000).astype(np.int64), axis=0, return_inverse=True); w = w.ravel(); par = np.arange(w.max() + 1)
    def f(a):
        while par[a] != a: par[a] = par[par[a]]; a = par[a]
        return a
    for a, c, e in w[I]: a, c, e = f(a), f(c), f(e); par[c] = a; par[f(e)] = a
    root = np.array([f(i) for i in range(len(par))])[w]; keep = np.ones(len(I), bool); tr = root[I[:, 0]]
    for r in np.unique(root):
        q = P[root == r]; c = (q.min(0) + q.max(0)) / 2 + np.array([0, -.27, .624])
        for n, L in P0:
            if any(np.abs(c - np.array(a)).max() < .0009 for a in L): m = tr == r; keep &= ~m; got[n].append((t, P, N, U, I[m]))
    body.append((t, P, N, U, I[keep]))
def pack(L):
    out = struct.pack('<I', len(L))
    for t, P, N, U, I in L: u, inv = np.unique(I, return_inverse=True); out += struct.pack('<III', t, len(u), I.size) + P[u].astype('<f4').tobytes() + N[u].astype('<f4').tobytes() + U[u].astype('<f4').tobytes() + inv.astype('<i4').tobytes()
    return struct.pack('<I', len(out)) + zlib.compress(out, 9)
mv = []
for n, L in P0:
    want = dict(P0)[n]; assert len(L and got[n]) == len(want), (n, len(got[n])); assert len({g[0] for g in got[n]}) == 1, n
    g = got[n]; off = 0; Ps = []; Ns = []; Us = []; Is = []
    for t, P, N, U, I in g: Ps.append(P); Ns.append(N); Us.append(U); Is.append(I + off); off += len(P)
    mv.append((g[0][0], np.concatenate(Ps), np.concatenate(Ns), np.concatenate(Us), np.concatenate(Is)))
open(D + 'cabin_body.part', 'wb').write(pack(body)); open(D + 'cabin_moving.part', 'wb').write(pack(mv)); print('body triangles', sum(len(q[4]) for q in body), ' moving pieces', len(mv), 'triangles', sum(len(q[4]) for q in mv))
