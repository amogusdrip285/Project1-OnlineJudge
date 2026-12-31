#include <bits/stdc++.h>
using namespace std;
using ll = long long;

struct Point {
    ll x, y;
};
int side(Point a, Point b, Point c) {
    __int128 z = (__int128)(b.x - a.x) * (c.y - a.y) - (__int128)(b.y - a.y) * (c.x - a.x);
    return (z > 0) - (z < 0);
}
bool overlap(ll a, ll b, ll c, ll d) { return max(min(a, b), min(c, d)) <= min(max(a, b), max(c, d)); }
int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int t;
    cin >> t;
    while (t--) {
        Point a, b, c, d;
        cin >> a.x >> a.y >> b.x >> b.y >> c.x >> c.y >> d.x >> d.y;
        bool meet = overlap(a.x, b.x, c.x, d.x) && overlap(a.y, b.y, c.y, d.y) &&
                    side(a, b, c) * side(a, b, d) <= 0 && side(c, d, a) * side(c, d, b) <= 0;
        cout << (meet ? "YES" : "NO") << "\n";
    }
}
