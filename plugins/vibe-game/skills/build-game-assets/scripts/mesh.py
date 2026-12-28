#!/usr/bin/env python3
"""mesh.py model.glb|model.obj ... [--json] : finds broken 3D models before they reach the game. Needs numpy.
inside_out  % of the surface that looks inwards (engines hide it: see-through wheels)
holes       length of open edges, compared with the size of the model
flipped     the same for edges between a face that looks out and one that looks in (a cup without a bottom)
loose       tiny pieces that float beside the model
It cannot judge shape or beauty: look at the model from front, back, both sides, above and below as well. A model made of open sheets on purpose (leaves, cloth) fails "holes": say so in your notes."""
import json, os, struct, sys
if __name__ == "__main__" and sys.argv[1:2] in (["-h"], ["--help"]): print(__doc__); sys.exit()      # before numpy is asked for
import numpy as np
LIMIT = {"inside_out": .5, "holes": 1.0, "flipped": .1, "loose": 25}

def obj(path):
    P, F = [], []
    for l in open(path, errors="replace", encoding="utf-8"):
        w = l.split()
        if w[:1] == ["v"]: P.append([float(x) for x in w[1:4]])
        elif w[:1] == ["f"]:
            i = [int(x.split("/")[0]) for x in w[1:]]; i = [x - 1 if x > 0 else len(P) + x for x in i]; F += [[i[0], i[k], i[k + 1]] for k in range(1, len(i) - 1)]
    return np.array(P, float), np.array(F, int)

def glb(path):
    b = open(path, "rb").read()
    if b[:4] != b"glTF": raise ValueError("not a .glb file")
    n = struct.unpack("<I", b[12:16])[0]; J = json.loads(b[20:20 + n]); D = b[28 + n:]
    if any("KHR_draco" in x or "meshopt" in x for x in J.get("extensionsRequired", [])): raise ValueError("compressed .glb: export it without Draco or meshopt")
    def acc(i):
        a = J["accessors"][i]; v = J["bufferViews"][a["bufferView"]]; t = np.dtype({5121: "<u1", 5123: "<u2", 5125: "<u4", 5126: "<f4"}[a["componentType"]]); c = {"SCALAR": 1, "VEC3": 3}[a["type"]]
        o = v.get("byteOffset", 0) + a.get("byteOffset", 0); s = v.get("byteStride", 0) or t.itemsize * c
        return np.ndarray((a["count"], c), t, D, o, (s, t.itemsize)).copy()
    def matrix(q):
        if "matrix" in q: return np.array(q["matrix"], float).reshape(4, 4).T
        x, y, z, w = q.get("rotation", (0, 0, 0, 1)); R = np.array([[1 - 2 * (y * y + z * z), 2 * (x * y - z * w), 2 * (x * z + y * w)], [2 * (x * y + z * w), 1 - 2 * (x * x + z * z), 2 * (y * z - x * w)], [2 * (x * z - y * w), 2 * (y * z + x * w), 1 - 2 * (x * x + y * y)]])
        M = np.eye(4); M[:3, :3] = R * np.array(q.get("scale", (1, 1, 1))); M[:3, 3] = q.get("translation", (0, 0, 0)); return M
    P, F, k = [], [], 0; N = J.get("nodes", []); roots = J["scenes"][J.get("scene", 0)]["nodes"] if J.get("scenes") else range(len(N)); todo = [(i, np.eye(4)) for i in roots]
    while todo:
        i, up = todo.pop(); M = up @ matrix(N[i]); todo += [(c, M) for c in N[i].get("children", [])]
        for p in J["meshes"][N[i]["mesh"]]["primitives"] if "mesh" in N[i] else []:
            if p.get("mode", 4) != 4: continue
            v = acc(p["attributes"]["POSITION"]).astype(float); f = acc(p["indices"]).ravel().astype(int) if "indices" in p else np.arange(len(v)); f = f[:len(f) // 3 * 3].reshape(-1, 3)
            P.append(v @ M[:3, :3].T + M[:3, 3]); F.append((f if np.linalg.det(M[:3, :3]) > 0 else f[:, ::-1]) + k); k += len(v)
    return np.concatenate(P), np.concatenate(F)

def pieces(n, E):                                                  # smallest corner number that can be reached: the name of the piece
    l = np.arange(n)
    while True:
        m = l.copy(); np.minimum.at(m, E[:, 0], l[E[:, 1]]); np.minimum.at(m, E[:, 1], l[E[:, 0]]); m = m[m]
        if (m == l).all(): return np.unique(l, return_inverse=True)[1].ravel()
        l = m

def check(P, F):
    if not len(F) or not np.isfinite(P).all() or not np.ptp(P, axis=0).max() > 0: raise ValueError("no usable surface: no triangles, all corners in one place, or a corner that is not a number")
    size = np.ptp(P, axis=0).max(); w = np.unique((P / (size * 1e-5)).round().astype(np.int64), axis=0, return_inverse=True)[1].ravel(); F = w[F]; Q = np.zeros((w.max() + 1, 3)); Q[w] = P      # corners at the same place are one
    F = F[(F[:, 0] != F[:, 1]) & (F[:, 1] != F[:, 2]) & (F[:, 0] != F[:, 2])]; n = len(Q); x = np.cross(Q[F[:, 1]] - Q[F[:, 0]], Q[F[:, 2]] - Q[F[:, 0]]); a = np.linalg.norm(x, axis=1) / 2; N = x / (2 * a[:, None] + 1e-30)
    if not a.sum() > 0: raise ValueError("no usable surface: every triangle is flat as a line")
    H = np.concatenate([F[:, [0, 1]], F[:, [1, 2]], F[:, [2, 0]]]); E = np.sort(H, 1); _, first, inv, cnt = np.unique(E[:, 0] * n + E[:, 1], return_index=True, return_inverse=True, return_counts=True); inv = inv.ravel(); L = np.linalg.norm(Q[E[first, 0]] - Q[E[first, 1]], axis=1)
    flip = (cnt == 2) & (np.abs(np.bincount(inv, np.where(H[:, 0] < H[:, 1], 1, -1), len(cnt))) == 2)                                                      # neighbours must run along their common edge in opposite directions
    part = pieces(n, E)[F[:, 0]]; k = part.max() + 1; area = np.bincount(part, a, k); C = Q[F].mean(1); c = np.stack([np.bincount(part, a * C[:, i], k) for i in range(3)], 1) / np.maximum(area, 1e-30)[:, None]
    openp = np.bincount(np.tile(part, 3), (cnt[inv] == 1).astype(float), k); vol = np.bincount(part, ((C - c[part]) * N).sum(1) * a, k); bad = (openp == 0) & (vol < 0) & (area > 0)
    lo, hi = np.full((k, 3), np.inf), np.full((k, 3), -np.inf); np.minimum.at(lo, part, Q[F].min(1)); np.maximum.at(hi, part, Q[F].max(1))
    return {"inside_out": round(100 * area[bad].sum() / area.sum(), 1), "holes": round(L[cnt == 1].sum() / size, 2), "flipped": round(L[flip].sum() / size, 2), "loose": int(((hi - lo).max(1) < size * .03).sum()), "triangles": len(F), "pieces": int(k), "size": [round(float(s), 3) for s in np.ptp(P, axis=0)]}

def reader(f):
    kind = os.path.splitext(f)[1].lower()
    if kind not in (".glb", ".obj"): raise SystemExit(f"{f}: only .glb and .obj can be checked, export it as one of these")
    return glb if kind == ".glb" else obj

def broken(r): return [k for k, top in LIMIT.items() if not r[k] <= top]      # written this way, NaN is broken too

def test():
    P = np.array([[x, y, z] for x in (0, 1) for y in (0, 1) for z in (0, 1)], float); g = np.array([[0, 1, 3], [0, 3, 2], [4, 6, 7], [4, 7, 5], [0, 4, 5], [0, 5, 1], [2, 3, 7], [2, 7, 6], [0, 2, 6], [0, 6, 4], [1, 5, 7], [1, 7, 3]])
    r = check(P, g); assert not broken(r) and r["pieces"] == 1 and r["triangles"] == 12, r
    assert broken(check(P, g[:, ::-1])) == ["inside_out"] and "holes" in broken(check(P, g[2:])) and "flipped" in broken(check(P, np.concatenate([g[:2, ::-1], g[2:]])))
    for p, f in ((P[:1], g[:0]), (P[:0], g[:0]), (np.where(P == P[3], np.nan, P), g), (P * 0, g), (P[:, :1] * [1, 2, 3], g)):
        try: check(p, f); raise AssertionError("a model without a usable surface passed")
        except ValueError as e: assert "no usable surface" in str(e), e
    print("ok")

if __name__ == "__main__":
    a = [x for x in sys.argv[1:] if x != "--json"]
    if a == ["--test"]: test(); sys.exit()
    if not a: sys.exit(__doc__)
    bad, out = 0, {}
    for f in a:
        try: r = check(*reader(f)(f))
        except ValueError as e: sys.exit(f"{f}: {e}")
        b = broken(r); bad += bool(b); n = os.path.splitext(os.path.basename(f))[0]; out.update({f"{n}.{k}": v for k, v in r.items() if k != "size"})
        if "--json" not in sys.argv: print(f"{n:20}", " ".join(f"{k} {v}" for k, v in r.items()), "| BROKEN: " + ", ".join(b) if b else "| ok")
    if "--json" in sys.argv: print(json.dumps(out))
    sys.exit(bad > 0)
