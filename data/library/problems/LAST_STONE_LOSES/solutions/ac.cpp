#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    vector<bool> wins(100001);
    wins[0] = true;
    for (int n = 1; n <= 100000; n++)
        for (int take : {1, 3, 4})
            if (take <= n && !wins[n - take]) wins[n] = true;
    int t, n;
    cin >> t;
    while (t--) {
        cin >> n;
        cout << (wins[n] ? "FIRST" : "SECOND") << "\n";
    }
}
