"""Limits of the two rivals, on streams (1153, 500) to (1153, 505) only"""
import sys; from exam import *
T = {("near", l): (lambda l=l: Late(Near(l))) for l in (1.2, 1.35, 1.5, 1.7, 2.0)} | {("doubt", l): (lambda l=l: LateDoubt(Doubt(l))) for l in (.6, .7, .8, .9)}; q = range(500, 506); O = play(T, [(1153, s) for s in q])
for n in T: print(*n, round(float(np.mean([pts(O[n, (1153, s)], 1) for s in q])), 4))
