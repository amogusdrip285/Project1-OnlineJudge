#include <bits/stdc++.h>
using namespace std;
using ll = long long;

using Complex = complex<double>;
void fft(vector<Complex>& a, bool back) {
    int n = a.size();
    for (int i = 1, j = 0; i < n; i++) {
        int bit = n / 2;
        for (; j & bit; bit /= 2) j ^= bit;
        j ^= bit;
        if (i < j) swap(a[i], a[j]);
    }
    for (int size = 2; size <= n; size *= 2) {
        vector<Complex> w(size / 2);
        for (int i = 0; i < size / 2; i++) w[i] = polar(1.0, (back ? -2 : 2) * M_PI * i / size);
        for (int i = 0; i < n; i += size)
            for (int j = 0; j < size / 2; j++) {
                Complex x = a[i + j], y = a[i + j + size / 2] * w[j];
                a[i + j] = x + y;
                a[i + j + size / 2] = x - y;
            }
    }
}
int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, k, m, x, size = 1;
    cin >> n >> k >> m;
    while (size < 2 * m + 1) size *= 2;
    vector<Complex> a(size), b(size);
    while (n--) cin >> x, a[x] += 1;
    while (k--) cin >> x, b[x] += 1;
    fft(a, false);
    fft(b, false);
    for (int i = 0; i < size; i++) a[i] *= b[i];
    fft(a, true);
    for (int s = 0; s <= 2 * m; s++) cout << llround(a[s].real() / size) << " ";
    cout << "\n";
}
