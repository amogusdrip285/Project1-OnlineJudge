#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    int n;
    cin >> n;
    vector<int> a(n);
    for (int& x : a) cin >> x;
    if (!prev_permutation(a.begin(), a.end())) cout << "FIRST";
    else
        for (int x : a) cout << x << " ";
    cout << "\n";
}
