#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    int n;
    cin >> n;
    vector<int> even, odd;
    while (n--) {
        int x;
        cin >> x;
        (x % 2 == 0 ? even : odd).push_back(x);
    }
    sort(even.begin(), even.end());
    sort(odd.rbegin(), odd.rend());
    for (int x : even) cout << x << " ";
    for (int x : odd) cout << x << " ";
    cout << "\n";
}
