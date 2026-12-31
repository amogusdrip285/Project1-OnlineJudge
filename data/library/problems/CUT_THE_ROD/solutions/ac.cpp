#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    int n;
    cin >> n;
    vector<ll> price(n + 1), best(n + 1);
    for (int i = 1; i <= n; i++) cin >> price[i];
    for (int length = 1; length <= n; length++)
        for (int i = 1; i <= length; i++) best[length] = max(best[length], price[i] + best[length - i]);
    cout << best[n] << "\n";
}
