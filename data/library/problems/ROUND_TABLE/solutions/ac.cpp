#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    int n;
    cin >> n;
    ll ways = 2;
    for (int i = 1; i < n; i++) ways = ways * i % 1000000007 * 2 % 1000000007;
    cout << ways << "\n";
}
