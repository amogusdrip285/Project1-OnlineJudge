#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    int n;
    cin >> n;
    priority_queue<ll, vector<ll>, greater<ll>> ropes;
    for (ll x; cin >> x;) ropes.push(x);
    ll cost = 0;
    while (ropes.size() > 1) {
        ll a = ropes.top();
        ropes.pop();
        a += ropes.top();
        ropes.pop();
        cost += a;
        ropes.push(a);
    }
    cout << cost << "\n";
}
