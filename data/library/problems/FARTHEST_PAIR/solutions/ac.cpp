#include <bits/stdc++.h>
using namespace std;
using ll = long long;

using Point = pair<ll, ll>;

__int128 area(Point a, Point b, Point c) {
    return (__int128)(b.first - a.first) * (c.second - a.second) - (__int128)(b.second - a.second) * (c.first - a.first);
}

ll square(Point a, Point b) {
    return (a.first - b.first) * (a.first - b.first) + (a.second - b.second) * (a.second - b.second);
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    vector<Point> p(n), hull;
    for (auto& [x, y] : p) cin >> x >> y;
    sort(p.begin(), p.end());
    p.erase(unique(p.begin(), p.end()), p.end());
    for (int side = 0; side < 2; side++) {
        size_t start = hull.size();
        for (Point q : p) {
            while (hull.size() >= start + 2 && area(hull[hull.size() - 2], hull.back(), q) <= 0) hull.pop_back();
            hull.push_back(q);
        }
        hull.pop_back();
        reverse(p.begin(), p.end());
    }
    int size = hull.size();
    ll best = 0;
    for (int i = 0, j = 1; i < size; i++) {
        int next = (i + 1) % size;
        while (area(hull[i], hull[next], hull[(j + 1) % size]) > area(hull[i], hull[next], hull[j])) j = (j + 1) % size;
        best = max({best, square(hull[i], hull[j]), square(hull[next], hull[j])});
    }
    cout << best << "\n";
}
