/* own packer: every open bin is kept as its own entry; no counting per room. t[s][r] = value of item s in a bin with room r; r == cap is a new bin */
int own_pack(const double *t, const int *x, int n, int cap, int *room){
  int open = 0, used = 0;
  for (int i = 0; i < n; i++) {
    int s = x[i], at = -1, r = cap; double v = t[s * (cap + 1) + cap];
    for (int j = 0; j < open; j++) if (room[j] >= s) { double w = t[s * (cap + 1) + room[j]]; if (w > v || (w == v && room[j] < r)) { v = w; r = room[j]; at = j; } }
    if (at < 0) { used++; at = open++; }
    room[at] = r - s; if (!room[at]) room[at] = room[--open];
  }
  return used; }
/* known rule "sum of squares": place the item so that the sum of squared numbers of bins per level is smallest afterwards */
int own_squares(const int *x, int n, int cap){
  int c[512] = {0}, used = 0;
  for (int i = 0; i < n; i++) {
    int s = x[i], best = cap; long low = 0; int first = 1;
    for (int r = s; r <= cap; r++) if (r == cap || c[r]) { long d = 0; if (r < cap) d += 1 - 2L * c[r]; if (r > s) d += 2L * c[r - s] + 1; if (first || d < low) { low = d; best = r; first = 0; } }
    if (best == cap) used++; else c[best]--;
    if (best > s) c[best - s]++; }
  return used; }
