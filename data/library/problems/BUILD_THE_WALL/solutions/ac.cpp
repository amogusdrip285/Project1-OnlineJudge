#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    int n;
    ll before = 0, steps = 0;
    cin >> n;
    while (n--) {
        ll h;
        cin >> h;
        steps += max(0LL, h - before);
        before = h;
    }
    cout << steps << "\n";
}
