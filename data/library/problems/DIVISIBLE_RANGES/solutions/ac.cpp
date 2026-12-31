#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    int n, m;
    cin >> n >> m;
    vector<ll> seen(m);
    seen[0] = 1;
    ll sum = 0, answer = 0;
    while (n--) {
        ll x;
        cin >> x;
        sum = ((sum + x) % m + m) % m;
        answer += seen[sum]++;
    }
    cout << answer << "\n";
}
