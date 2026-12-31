#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    string a, b;
    cin >> a >> b;
    cout << ((a[0] + a[1]) % 2 == (b[0] + b[1]) % 2 ? "YES" : "NO") << "\n";
}
