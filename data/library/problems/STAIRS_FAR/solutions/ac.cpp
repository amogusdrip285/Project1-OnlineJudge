#include <bits/stdc++.h>
using namespace std;
using ll = long long;

const int S = 30;
const ll P = 1000000007;
using Matrix = array<array<ll, S>, S>;
Matrix times(const Matrix& a, const Matrix& b) {
    Matrix c{};
    for (int i = 0; i < S; i++)
        for (int t = 0; t < S; t++)
            for (int j = 0; j < S; j++) c[i][j] = (c[i][j] + a[i][t] * b[t][j]) % P;
    return c;
}
int main() {
    ll n;
    int k;
    cin >> n >> k;
    Matrix step{}, result{};
    for (int i = 0; i < S; i++) result[i][i] = 1;
    while (k--) {
        int x;
        cin >> x;
        step[0][x - 1] = 1;
    }
    for (int i = 1; i < S; i++) step[i][i - 1] = 1;
    for (; n > 0; n /= 2) {
        if (n % 2) result = times(result, step);
        step = times(step, step);
    }
    cout << result[0][0] << "\n";
}
