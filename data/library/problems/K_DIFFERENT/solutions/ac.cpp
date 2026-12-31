#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, k;
    cin >> n >> k;
    vector<int> a(n);
    map<int, int> count;
    int best = 0;
    for (int r = 0, l = 0; r < n; r++) {
        cin >> a[r];
        count[a[r]]++;
        for (; (int)count.size() > k; l++)
            if (--count[a[l]] == 0) count.erase(a[l]);
        best = max(best, r - l + 1);
    }
    cout << best << "\n";
}
