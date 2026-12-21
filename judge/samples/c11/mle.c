#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define CHUNKS 300
#define CHUNK_BYTES (1024U * 1024U)

static char *blocks[CHUNKS];

int main(void) {
    for (int i = 0; i < CHUNKS; i++) {
        blocks[i] = (char *)malloc(CHUNK_BYTES);
        if (!blocks[i]) {
            perror("malloc");
            return 1;
        }
        memset(blocks[i], 1, CHUNK_BYTES);
    }
    return blocks[0][0] == 0 ? 1 : 0;
}
