#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    int n;
    cin >> n;
    ll before = 1, now = 0;
    for (int i = 2; i <= n; i++) {
        ll next = (i - 1) * (before + now) % 1000000007;
        before = now;
        now = next;
    }
    cout << now << "\n";
}
