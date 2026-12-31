/* One bounded BFS per vertex, including the center. Python validates the CSR. */
#include <stdint.h>
#include <stdlib.h>

int32_t count_prefix(int32_t n, const int32_t *offset, const int32_t *adj,
                     int64_t *totals, int early) {
    int32_t *queue = malloc((size_t)n * sizeof(int32_t));
    int32_t *seen = calloc((size_t)n, sizeof(int32_t));
    if (!queue || !seen) {
        free(queue);
        free(seen);
        return -1;
    }
    int32_t used = 0;
    for (int32_t s = 0; s < n; ++s) {
        const int32_t mark = s+1;
        seen[s] = mark;
        queue[0] = s;
        int32_t head = 0, tail = 1, k = 0;
        for (int depth = 1; depth <= 64; ++depth) {
            const int32_t boundary = tail;
            while (head < boundary) {
                int32_t u = queue[head++];
                for (int32_t e = offset[u]; e < offset[u+1]; ++e) {
                    int32_t v = adj[e];
                    if (seen[v] != mark) {
                        seen[v] = mark;
                        queue[tail++] = v;
                    }
                }
            }
            if (depth == (8 << k)) totals[k++] += tail;
        }
        used = mark;
        if (early && 10*(totals[3]+n-used) > (int64_t)n*n) break;
    }
    free(queue);
    free(seen);
    return used;
}
