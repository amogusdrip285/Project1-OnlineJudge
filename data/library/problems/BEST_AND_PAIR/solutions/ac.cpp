#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    int n;
    cin >> n;
    vector<int> a(n);
    for (int& x : a) cin >> x;
    int best = 0;
    for (int bit = 29; bit >= 0; bit--) {
        int want = best | 1 << bit;
        if (count_if(a.begin(), a.end(), [&](int x) { return (x & want) == want; }) >= 2) best = want;
    }
    cout << best << "\n";
}
