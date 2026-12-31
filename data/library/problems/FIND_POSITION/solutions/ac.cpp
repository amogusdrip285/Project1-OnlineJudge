#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    int n, x, first = -1, last = -1;
    cin >> n >> x;
    for (int i = 1; i <= n; i++) {
        int a;
        cin >> a;
        if (a != x) continue;
        if (first == -1) first = i;
        last = i;
    }
    if (first == -1) cout << "-1\n";
    else cout << first << " " << last << "\n";
}
