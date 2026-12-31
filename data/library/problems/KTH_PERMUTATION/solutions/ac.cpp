#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    int n;
    ll k, block = 1;
    cin >> n >> k;
    k--;
    vector<int> rest;
    for (int i = 1; i <= n; i++) {
        rest.push_back(i);
        block *= i;
    }
    for (int left = n; left > 0; left--) {
        block /= left;
        int i = k / block;
        k %= block;
        cout << rest[i] << " ";
        rest.erase(rest.begin() + i);
    }
    cout << "\n";
}
