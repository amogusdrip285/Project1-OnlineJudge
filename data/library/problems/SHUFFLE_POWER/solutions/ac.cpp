#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    int n;
    ll k;
    cin >> n >> k;
    vector<int> p(n + 1), after(n + 1);
    for (int i = 1; i <= n; i++) cin >> p[i];
    for (int i = 1; i <= n; i++) {
        if (after[i]) continue;
        vector<int> cycle{i};
        for (int x = p[i]; x != i; x = p[x]) cycle.push_back(x);
        for (size_t j = 0; j < cycle.size(); j++) after[cycle[j]] = cycle[(j + k) % cycle.size()];
    }
    for (int i = 1; i <= n; i++) cout << after[i] << " ";
    cout << "\n";
}
