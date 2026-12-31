#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    map<int, int> added;  // number -> when
    for (int i = 0; i < n; i++) {
        int x, parent = 0, latest = -1;
        cin >> x;
        auto after = added.upper_bound(x);
        if (after != added.end()) latest = after->second, parent = after->first;
        if (after != added.begin()) {
            auto before = prev(after);
            if (before->second > latest) parent = before->first;
        }
        added[x] = i;
        cout << parent << " ";
    }
    cout << "\n";
}
