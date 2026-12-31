/* Each bit represents a distinct origin. Frontier advances one hop at a time. */
#include <stdint.h>
#include <stdlib.h>

int bitsums(int32_t n, const int32_t *offset, const int32_t *adj,
            const int32_t *order, int64_t *totals, int32_t *sizes) {
    uint64_t *seen = calloc(n, sizeof(*seen));
    uint64_t *front = calloc(n, sizeof(*front));
    uint64_t *pending = calloc(n, sizeof(*pending));
    int32_t *active = malloc(n*sizeof(*active));
    int32_t *next = malloc(n*sizeof(*next));
    int32_t *reset = malloc(n*sizeof(*reset));
    int success = 0;
    if (!seen || !front || !pending || !active || !next || !reset) goto cleanup;
    for (int32_t start = 0; start < n; start += 64) {
        int32_t count = 0;
        for (; count < 64 && start+count < n; ++count) {
            int32_t v = order[start+count];
            active[count] = reset[count] = v;
            seen[v] = front[v] = UINT64_C(1) << count;
        }
        int32_t visited = count;
        int32_t counts[64] = {0};
        int64_t total = count;
        int k = 0;
        for (int hop = 1; hop <= 64; ++hop) {
            int32_t length = 0;
            for (int32_t i = 0; i < count; ++i) {
                int32_t u = active[i];
                for (int32_t j = offset[u]; j < offset[u+1]; ++j) {
                    int32_t v = adj[j];
                    uint64_t add = front[u] & ~seen[v];
                    if (!add) continue;
                    if (!seen[v]) reset[visited++] = v;
                    if (!pending[v]) next[length++] = v;
                    seen[v] |= add;
                    pending[v] |= add;
                }
            }
            for (int32_t i = 0; i < length; ++i) {
                int32_t v = next[i];
                front[v] = pending[v];
                pending[v] = 0;
                total += __builtin_popcountll(front[v]);
                if (sizes) {
                    for (uint64_t bits = front[v]; bits; bits &= bits-1) {
                        ++counts[__builtin_ctzll(bits)];
                    }
                }
            }
            int32_t *swap = active;
            active = next;
            next = swap;
            count = length;
            if (hop == (8 << k)) totals[k++] += total;
        }
        if (sizes) {
            for (int j = 0; j < 64 && start+j < n; ++j)
                sizes[order[start+j]] = counts[j]+1;
        }
        for (int32_t i = 0; i < visited; ++i) seen[reset[i]] = 0;
    }
    success = 1;
cleanup:
    free(seen);
    free(front);
    free(pending);
    free(active);
    free(next);
    free(reset);
    return success;
}
