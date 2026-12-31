#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    const int N = 1000000;
    vector<bool> prime(N + 1, true);
    for (int i = 2; i * i <= N; i++)
        if (prime[i])
            for (int j = i * i; j <= N; j += i) prime[j] = false;
    int t;
    cin >> t;
    while (t--) {
        int n, p = 2;
        cin >> n;
        while (!prime[p] || !prime[n - p]) p++;
        cout << p << " " << n - p << "\n";
    }
}
