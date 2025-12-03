#include <stdio.h>

int main() {
    int acc = 0;
    for (int i = 0; i < 30000000; i++) {
        if ((i % 100) < 50)
            acc += (i % 10);
        else
            acc -= (i % 7);
    }
    printf("%d\n", acc);
    return 0;
}
