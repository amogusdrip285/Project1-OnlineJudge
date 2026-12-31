#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    int n, k;
    cin >> n >> k;
    const ll FAR = LLONG_MAX / 2;
    vector<ll> cost(1 << k, FAR);
    cost[0] = 0;
    while (n--) {
        ll pay;
        string word;
        cin >> pay >> word;
        int skills = stoi(word, nullptr, 2);
        for (int set = (1 << k) - 1; set >= 0; set--) cost[set | skills] = min(cost[set | skills], cost[set] + pay);
    }
    cout << (cost.back() == FAR ? -1 : cost.back()) << "\n";
}
