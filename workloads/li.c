#include <stdio.h>

int main() {
    int acc = 0;
    for (int i = 0; i < 12000000; i++) {
        if (i % 2 == 0)
            acc++;
        else if (i % 3 == 0)
            acc -= 2;
        else
            acc += (i & 1);
    }
    printf("%d\n", acc);
    return 0;
}
