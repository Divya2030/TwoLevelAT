#include <stdio.h>

int main() {
    int x = 0;
    for (int i = 0; i < 20000000; i++) {
        if ((i * 13) & 1)
            x++;
        else
            x--;
    }
    printf("%d\n", x);
    return 0;
}
