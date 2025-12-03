#include <stdio.h>

int main() {
    int s = 0;
    for (int i = 0; i < 15000000; i++) {
        int t = (i * 7) ^ (i >> 3);
        if ((t & 3) == 0)
            s += 1;
        else if ((t & 3) == 1)
            s -= 1;
        else if ((t & 3) == 2)
            s += 2;
        else
            s -= 2;
    }
    printf("%d\n", s);
    return 0;
}
