#include <stdio.h>

int main() {
    int out = 0;
    for (int i = 0; i < 22000000; i++) {
        int v = (i * 5) ^ (i >> 4);
        if (v < 1000000)
            out += (v & 3);
        else
            out -= (v & 7);
    }
    printf("%d\n", out);
    return 0;
}
