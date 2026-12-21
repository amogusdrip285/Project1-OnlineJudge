#include <stdio.h>

/* Correct only when both numbers are non-negative -> some tests pass, some fail (PARTIAL). */
int main(void) {
    long long a, b;
    if (scanf("%lld %lld", &a, &b) == 2) {
        printf("%lld\n", (a < 0 || b < 0) ? 0 : a + b);
    }
    return 0;
}
