#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    int n;
    ll c;
    cin >> n >> c;
    // best[i] = min over j of best[j] + (s[i] - s[j])^2 + c: the lines y = -2 s[j] x + best[j] + s[j]^2.
    deque<pair<ll, ll>> lines{{0, 0}};
    auto at = [](pair<ll, ll> line, ll x) { return line.first * x + line.second; };
    ll sum = 0, best = 0;
    for (int i = 0; i < n; i++) {
        ll x;
        cin >> x;
        sum += x;
        while (lines.size() > 1 && at(lines[1], sum) <= at(lines[0], sum)) lines.pop_front();
        best = at(lines[0], sum) + sum * sum + c;
        pair<ll, ll> line{-2 * sum, best + sum * sum};
        if (line.first == lines.back().first) {
            if (line.second >= lines.back().second) continue;
            lines.pop_back();
        }
        while (lines.size() > 1) {
            auto [a, b] = lines[lines.size() - 2];
            auto [d, e] = lines.back();
            // The middle line is useless if the new one beats it where it would start to win.
            if ((__int128)(line.second - b) * (a - d) > (__int128)(e - b) * (a - line.first)) break;
            lines.pop_back();
        }
        lines.push_back(line);
    }
    cout << best << "\n";
}
