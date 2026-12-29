/* SS' of Csirik, Johnson, Kenyon, Orlin, Shor, Weber (J. ACM 2006), section 3.2, written from the paper: smallest sum of squares, but no bin at a dead-end level
   (a level the sizes seen so far cannot fill up to 100) unless a new bin is the only way left. Ties as in pack.c. */
int ssprime(int *N, const int *it, int n, char *seen, char *reach) {
  int neu = 0;
  for (int i = 0; i < n; i++) {
    int s = it[i], h = 0, g;
    if (!seen[s]) { seen[s] = 1; for (g = 0; g <= 100; g++) reach[g] = g == 0; for (g = 1; g <= 100; g++) for (int z = 1; z <= g; z++) if (seen[z] && reach[g - z]) { reach[g] = 1; break; } }
    int open = reach[100 - s], best = open ? 2 * N[s] + 1 : 1 << 30;
    for (g = 100 - s; g > 0; g--) if (N[g] && reach[100 - g - s]) { int d = 1 - 2 * N[g] + (g + s < 100 ? 2 * N[g + s] + 1 : 0); if (d < best) { best = d; h = g; } }
    if (h) N[h]--; else neu++;
    if (h + s < 100) N[h + s]++;
  }
  return neu;
}
