#include <iostream>

const long long MOD = 1000000007;

struct Matrix {
    long long a, b, c, d;
};

Matrix operator*(const Matrix &x, const Matrix &y) {
    return {(x.a * y.a + x.b * y.c) % MOD, (x.a * y.b + x.b * y.d) % MOD,
            (x.c * y.a + x.d * y.c) % MOD, (x.c * y.b + x.d * y.d) % MOD};
}

int main() {
    long long n;
    std::cin >> n;
    Matrix result = {1, 0, 0, 1}, step = {1, 1, 1, 0};
    for (; n; n /= 2) {
        if (n % 2) result = result * step;
        step = step * step;
    }
    std::cout << result.b << "\n";
}
