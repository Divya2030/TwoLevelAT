#include <stdio.h>

int main() {
    int x = 1;
    for (int i = 0; i < 25000000; i++) {
        int h = (i * 1103515245 + 12345) & 0x7fffffff;
        if (h & 1)
            x ^= h;
        else
            x += h;

        if ((h & 7) == 0)
            x >>= 1;
        else
            x <<= 1;
    }
    printf("%d\n", x);
    return 0;
}
