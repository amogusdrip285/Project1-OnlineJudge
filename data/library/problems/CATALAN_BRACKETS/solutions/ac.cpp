#include <bits/stdc++.h>
using namespace std;
using ll = long long;

const ll P = 1000000007;
ll power(ll a, ll b) {
    ll result = 1;
    for (; b > 0; b /= 2, a = a * a % P)
        if (b % 2) result = result * a % P;
    return result;
}
int main() {
    int n, open = 0, closed = 0;
    string s;
    cin >> n >> s;
    for (char c : s) {
        c == '(' ? open++ : closed++;
        if (closed > open || open > n) {
            cout << "0\n";
            return 0;
        }
    }
    vector<ll> f(2 * n + 2, 1);
    for (int i = 1; i <= 2 * n; i++) f[i] = f[i - 1] * i % P;
    auto choose = [&](int a, int b) {
        return b < 0 || b > a ? 0 : f[a] * power(f[b] * f[a - b] % P, P - 2) % P;
    };
    int a = n - open, b = n - closed;
    cout << (choose(a + b, a) - choose(a + b, b + 1) + P) % P << "\n";
}
