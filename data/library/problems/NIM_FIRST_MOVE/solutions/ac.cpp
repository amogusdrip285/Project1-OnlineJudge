#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    int n;
    cin >> n;
    vector<int> a(n);
    int all = 0, moves = 0;
    for (int& x : a) cin >> x, all ^= x;
    for (int x : a) moves += (x ^ all) < x;
    cout << moves << "\n";
}
