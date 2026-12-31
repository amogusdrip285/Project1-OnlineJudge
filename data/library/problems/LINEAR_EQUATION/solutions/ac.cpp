#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    int a, b;
    cin >> a >> b;
    if (a == 0) cout << (b == 0 ? "ANY" : "NONE") << "\n";
    else if (b % a != 0) cout << "NONE\n";
    else cout << -b / a << "\n";
}
