/* rules: 0 best fit, 1 worst fit, 2 sum of squares, 3 careful fit; N[h] open bins filled to h; same ties as closed_loop/loop.py */
int pack(int *N, const int *it, int n, int rule) {
  int neu = 0;
  for (int i = 0; i < n; i++) {
    int s = it[i], h = 0, g;
    if (rule == 0) { for (g = 100 - s; g > 0; g--) if (N[g]) { h = g; break; } }
    else if (rule == 1) { for (g = 1; g <= 100 - s; g++) if (N[g]) { h = g; break; } }
    else if (rule == 3) { int first = 0; for (g = 100 - s; g > 0; g--) if (N[g]) { if (!first) first = g; int r = 100 - g - s; if (r == 0 || r >= 10) { h = g; break; } } if (!h) h = first; }
    else { int best = 2 * N[s] + 1; for (g = 100 - s; g > 0; g--) if (N[g]) { int d = 1 - 2 * N[g] + (g + s < 100 ? 2 * N[g + s] + 1 : 0); if (d < best) { best = d; h = g; } } }
    if (h) N[h]--; else neu++;
    if (h + s < 100) N[h + s]++;
  }
  return neu;
}
