/* Five exact methods for the 0/1 knapsack problem. Every method returns the best total profit, or -1 when its number of basic steps would pass `cap`. *steps = steps used. */
#include <stdlib.h>
#include <string.h>
typedef long long L;
static int less(L pa, L wa, L pb, L wb){ return (__int128)pa * wb > (__int128)pb * wa; }
L by_weight(const L *p, const L *w, int n, L C, L cap, L *steps){          /* table over capacity */
  *steps = cap; if (C > cap / (n ? n : 1) || C > 60000000) return -1;
  L *t = calloc(C + 1, sizeof(L)), k = 0; for (int i = 0; i < n; i++) { for (L c = C; c >= w[i]; c--) { L v = t[c - w[i]] + p[i]; if (v > t[c]) t[c] = v; } if (C >= w[i]) k += C - w[i] + 1; k++; }
  L r = t[C]; free(t); *steps = k + C; return r; }
L by_profit(const L *p, const L *w, int n, L C, L cap, L *steps){          /* table over profit: least weight for each profit */
  L P = 0; for (int i = 0; i < n; i++) P += p[i]; *steps = cap; if (P > cap / (n ? n : 1) || P > 60000000) return -1;
  L *t = malloc((P + 1) * sizeof(L)), k = P, top = 0; for (L i = 1; i <= P; i++) t[i] = 1LL << 60; t[0] = 0;
  for (int i = 0; i < n; i++) { top += p[i]; for (L q = top; q >= p[i]; q--) { L v = t[q - p[i]] + w[i]; if (v < t[q]) t[q] = v; } k += top - p[i] + 1; }
  L r = P; while (t[r] > C) r--; free(t); *steps = k; return r; }
typedef struct { L w, p; } S;
static S *grow(const L *p, const L *w, int n, L C, L cap, L *k, L *size){  /* all undominated part sums, sorted by weight; NULL when over cap */
  S *a = malloc(sizeof(S)); a[0] = (S){0, 0}; L m = 1;
  for (int i = 0; i < n; i++) {
    *k += 2 * m; if (*k > cap) { free(a); return 0; }
    S *b = malloc(2 * m * sizeof(S)); L x = 0, y = 0, z = 0, best = -1;
    while (x < m || y < m) { S s; if (y >= m || (x < m && (a[x].w < a[y].w + w[i] || (a[x].w == a[y].w + w[i] && a[x].p >= a[y].p + p[i])))) s = a[x++]; else { s = (S){a[y].w + w[i], a[y].p + p[i]}; y++; } if (s.w <= C && s.p > best) { b[z++] = s; best = s.p; } }
    free(a); a = b; m = z; }
  *size = m; return a; }
L lists(const L *p, const L *w, int n, L C, L cap, L *steps){             /* list of undominated part sums */
  L k = 0, m; S *a = grow(p, w, n, C, cap, &k, &m); *steps = cap; if (!a) return -1; L r = a[m - 1].p; free(a); *steps = k; return r; }
L halves(const L *p, const L *w, int n, L C, L cap, L *steps){            /* two halves, each as a list, then joined */
  L k = 0, m, q; int h = n / 2; *steps = cap; S *a = grow(p, w, h, C, cap, &k, &m); if (!a) return -1; S *b = grow(p + h, w + h, n - h, C, cap, &k, &q); if (!b) { free(a); return -1; }
  L r = 0, j = q - 1; for (L i = 0; i < m; i++) { while (j >= 0 && a[i].w + b[j].w > C) j--; if (j < 0) break; if (a[i].p + b[j].p > r) r = a[i].p + b[j].p; } free(a); free(b); *steps = k + m + q; return r; }
typedef struct { const L *p, *w; int n; L cap, k, best; } B;
static void walk(B *b, int i, L C, L got){                               /* depth first, with the fractional bound */
  if (b->k > b->cap) return; if (got > b->best) b->best = got; if (i == b->n) return;
  L c = C, v = got; int j = i; while (j < b->n && b->w[j] <= c) { c -= b->w[j]; v += b->p[j]; j++; } b->k += j - i + 2;
  if (j == b->n) { if (v > b->best) b->best = v; return; } v += (L)((__int128)c * b->p[j] / b->w[j]); if (v <= b->best) return;
  if (b->w[i] <= C) walk(b, i + 1, C - b->w[i], got + b->p[i]); walk(b, i + 1, C, got); }
L branch(const L *p, const L *w, int n, L C, L cap, L *steps){
  L *q = malloc(2 * n * sizeof(L)), *u = q + n; for (int i = 0; i < n; i++) { int j = i; while (j && less(p[i], w[i], q[j - 1], u[j - 1])) { q[j] = q[j - 1]; u[j] = u[j - 1]; j--; } q[j] = p[i]; u[j] = w[i]; }
  B b = {q, u, n, cap, 0, 0}; walk(&b, 0, C, 0); free(q); *steps = b.k > cap ? cap : b.k; return b.k > cap ? -1 : b.best; }
