#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    int n;
    cin >> n;
    ll product = 1;
    for (int i = 2; i <= n; i++) product *= i;
    cout << product << "\n";
}
