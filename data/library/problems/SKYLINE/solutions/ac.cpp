#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    vector<pair<int, int>> events;  // place, height (negative: the building ends)
    while (n--) {
        int l, r, h;
        cin >> l >> r >> h;
        events.push_back({l, h});
        events.push_back({r, -h});
    }
    sort(events.begin(), events.end());
    multiset<int> heights{0};
    vector<pair<int, int>> outline;
    int now = 0;
    for (size_t i = 0; i < events.size();) {
        int place = events[i].first;
        for (; i < events.size() && events[i].first == place; i++) {
            int h = events[i].second;
            if (h > 0) heights.insert(h);
            else heights.erase(heights.find(-h));
        }
        if (*heights.rbegin() != now) outline.push_back({place, now = *heights.rbegin()});
    }
    cout << outline.size() << "\n";
    for (auto [place, h] : outline) cout << place << " " << h << "\n";
}
