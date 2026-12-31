#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    int x, y;
    cin >> x >> y;
    if (x == 0 || y == 0) cout << "AXIS\n";
    else if (y > 0) cout << (x > 0 ? 1 : 2) << "\n";
    else cout << (x < 0 ? 3 : 4) << "\n";
}
