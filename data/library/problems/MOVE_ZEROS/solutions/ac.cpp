#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    int n;
    cin >> n;
    vector<int> a;
    for (int i = 0; i < n; i++) {
        int x;
        cin >> x;
        if (x != 0) a.push_back(x);
    }
    a.resize(n);
    for (int x : a) cout << x << " ";
    cout << "\n";
}
