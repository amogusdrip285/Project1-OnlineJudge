#include <bits/stdc++.h>
using namespace std;
using ll = long long;

const ll MOD = 1000000007;
using Matrix = vector<vector<ll>>;

int m;

Matrix times(const Matrix& a, const Matrix& b) {
    int n = b.size();
    Matrix c(n, vector<ll>(n));
    for (int i = 0; i < n; i++)
        for (int k = 0; k < n; k++)
            for (int j = 0; j < n; j++) c[i][j] = (c[i][j] + a[i][k] * b[k][j]) % MOD;
    return c;
}

// Fills one column from the given row on; `out` collects the fields that stick out.
void fill_column(Matrix& step, int start, int filled, int out, int row) {
    if (row == m) {
        step[start][out]++;
        return;
    }
    if (filled >> row & 1) return fill_column(step, start, filled, out, row + 1);
    fill_column(step, start, filled, out | 1 << row, row + 1);
    if (row + 1 < m && !(filled >> (row + 1) & 1)) fill_column(step, start, filled, out, row + 2);
}

int main() {
    ll n;
    cin >> m >> n;
    int size = 1 << m;
    Matrix step(size, vector<ll>(size)), result = step;
    for (int i = 0; i < size; i++) result[i][i] = 1, fill_column(step, i, i, 0, 0);
    for (; n > 0; n /= 2) {
        if (n % 2 == 1) result = times(result, step);
        step = times(step, step);
    }
    cout << result[0][0] << "\n";
}
