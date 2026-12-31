#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int n, ways;
vector<int> ring{1}, first_ring;
bool used[13];

bool prime(int x) {
    for (int d = 2; d * d <= x; d++)
        if (x % d == 0) return false;
    return x > 1;
}

void extend() {
    if ((int)ring.size() == n) {
        if (!prime(ring.back() + 1)) return;
        if (ways++ == 0) first_ring = ring;
        return;
    }
    for (int x = 2; x <= n; x++) {
        if (used[x] || !prime(ring.back() + x)) continue;
        used[x] = true;
        ring.push_back(x);
        extend();
        ring.pop_back();
        used[x] = false;
    }
}

int main() {
    cin >> n;
    extend();
    cout << ways << "\n";
    if (ways == 0) cout << "-1";
    for (int x : first_ring) cout << x << " ";
    cout << "\n";
}
