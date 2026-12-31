#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, m;
    cin >> n >> m;
    multiset<int> tickets;
    while (n--) {
        int price;
        cin >> price;
        tickets.insert(price);
    }
    while (m--) {
        int limit;
        cin >> limit;
        auto it = tickets.upper_bound(limit);
        if (it == tickets.begin()) cout << "-1\n";
        else {
            cout << *--it << "\n";
            tickets.erase(it);
        }
    }
}
