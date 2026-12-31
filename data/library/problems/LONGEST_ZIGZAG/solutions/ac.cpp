#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, before, up = 1, down = 1;
    cin >> n >> before;
    while (--n) {
        int x;
        cin >> x;
        if (x > before) up = down + 1;
        if (x < before) down = up + 1;
        before = x;
    }
    cout << max(up, down) << "\n";
}
