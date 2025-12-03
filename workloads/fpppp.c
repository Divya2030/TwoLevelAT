#include <stdio.h>

int main() {
    int r = 0;
    for (int i = 0; i < 20000000; i++) {
        float x = (i % 5000) * 0.003f;
        float y = (i & 127) * 0.01f;
        if (x * x + y * y > 50.0f)
            r++;
        else
            r--;
    }
    printf("%d\n", r);
    return 0;
}
