#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    int n;
    cin >> n;
    vector<ll> ways(n + 1);
    ways[0] = 1;
    for (int s = 1; s <= n; s++) {
        for (int last = 1; last <= min(6, s); last++) ways[s] += ways[s - last];
        ways[s] %= 1000000007;
    }
    cout << ways[n] << "\n";
}
