#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ll n, k;
    cin >> n >> k;
    vector<int> a(n);
    for (int& x : a) cin >> x;
    int low = 0, high = 1000000000;
    while (low < high) {
        int mid = low + (high - low + 1) / 2;
        ll pieces = 0;
        for (int x : a) pieces += x / mid;
        if (pieces >= k) low = mid;
        else high = mid - 1;
    }
    cout << low << "\n";
}
