#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    int n, before = 0;
    cin >> n;
    for (int i = 1; i <= n; i++) {
        int x;
        cin >> x;
        if (x < before) {
            cout << i << "\n";
            return 0;
        }
        before = x;
    }
    cout << "SORTED\n";
}
