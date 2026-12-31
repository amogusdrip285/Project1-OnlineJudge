#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ll n, k;
    cin >> n >> k;
    vector<int> a(n);
    for (int& x : a) cin >> x;
    k %= n;
    rotate(a.begin(), a.end() - k, a.end());
    for (int x : a) cout << x << " ";
    cout << "\n";
}
