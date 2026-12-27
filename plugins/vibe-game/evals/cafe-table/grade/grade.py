"""grade.py <folder with cafe_table.obj> : measures the model from outside. Needs numpy. Parts are found by touching corners; contact between parts is judged by their boxes, so a part inside the outline of another counts as touching."""
import json, os, sys
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../skills/build-game-assets/scripts")); import mesh
P, F = mesh.obj(os.path.join(sys.argv[1], "cafe_table.obj")); r = mesh.check(P, F); size = np.ptp(P, axis=0).max(); w = np.unique((P / (size * 1e-5)).round().astype(np.int64), axis=0, return_inverse=True)[1].ravel()
G = w[F]; part = mesh.pieces(w.max() + 1, np.sort(np.concatenate([G[:, [0, 1]], G[:, [1, 2]], G[:, [2, 0]]]), 1)); V = part[w]; B = [(P[V == k].min(0), P[V == k].max(0)) for k in np.unique(V[F])]
near = lambda a, b: max((max(a[0][i] - b[1][i], b[0][i] - a[1][i]) for i in range(3))) <= .001
ok = {i for i, b in enumerate(B) if b[0][2] <= .002}; todo = list(ok)
while todo: a = todo.pop(); new = [i for i in range(len(B)) if i not in ok and near(B[a], B[i])]; ok |= set(new); todo += new
print(json.dumps({"broken": mesh.broken(r), **{k: r[k] for k in ("inside_out", "holes", "flipped", "loose", "pieces", "triangles", "size")}, "floating_parts": len(B) - len(ok), "lowest_point_m": round(float(P[:, 2].min()), 3)}))
