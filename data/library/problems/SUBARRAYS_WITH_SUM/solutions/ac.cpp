#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ll n, s;
    cin >> n >> s;
    map<ll, int> seen{{0, 1}};
    ll sum = 0, answer = 0;
    for (int i = 0; i < n; i++) {
        ll x;
        cin >> x;
        sum += x;
        auto found = seen.find(sum - s);
        if (found != seen.end()) answer += found->second;
        seen[sum]++;
    }
    cout << answer << "\n";
}
