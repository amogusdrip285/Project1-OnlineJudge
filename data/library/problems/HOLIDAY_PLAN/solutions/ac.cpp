#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    int swim = 0, hike = 0, paint = 0;
    while (n--) {
        int a, b, c;
        cin >> a >> b >> c;
        a += max(hike, paint);
        b += max(swim, paint);
        c += max(swim, hike);
        swim = a, hike = b, paint = c;
    }
    cout << max({swim, hike, paint}) << "\n";
}
