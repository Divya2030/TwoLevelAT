#include <stdio.h>

int main() {
    int sum = 0;
    for (int i = 0; i < 18000000; i++) {
        float a = (i & 255) * 0.1f;
        float b = (i >> 5) * 0.02f;
        if (a * b > 50.0f)
            sum++;
        else
            sum--;
    }
    printf("%d\n", sum);
    return 0;
}
