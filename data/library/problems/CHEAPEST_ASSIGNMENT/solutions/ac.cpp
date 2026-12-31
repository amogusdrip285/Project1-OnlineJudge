#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    vector<vector<ll>> pay(n + 1, vector<ll>(n + 1));
    for (int i = 1; i <= n; i++)
        for (int j = 1; j <= n; j++) cin >> pay[i][j];
    vector<ll> row(n + 1), column(n + 1);
    vector<int> worker(n + 1), from(n + 1);
    for (int i = 1; i <= n; i++) {
        vector<ll> least(n + 1, LLONG_MAX);
        vector<bool> used(n + 1);
        int job = 0;
        worker[0] = i;
        while (worker[job] != 0) {
            used[job] = true;
            int w = worker[job], next = 0;
            ll step = LLONG_MAX;
            for (int j = 1; j <= n; j++) {
                if (used[j]) continue;
                ll rest = pay[w][j] - row[w] - column[j];
                if (rest < least[j]) least[j] = rest, from[j] = job;
                if (least[j] < step) step = least[j], next = j;
            }
            for (int j = 0; j <= n; j++) {
                if (used[j]) row[worker[j]] += step, column[j] -= step;
                else if (least[j] != LLONG_MAX) least[j] -= step;
            }
            job = next;
        }
        for (; job != 0; job = from[job]) worker[job] = worker[from[job]];
    }
    ll total = 0;
    for (int j = 1; j <= n; j++) total += pay[worker[j]][j];
    cout << total << "\n";
}
