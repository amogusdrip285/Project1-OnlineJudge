#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    int m, y;
    cin >> m >> y;
    bool leap = (y % 4 == 0 && y % 100 != 0) || y % 400 == 0;
    if (m == 2) cout << (leap ? 29 : 28) << "\n";
    else if (m == 4 || m == 6 || m == 9 || m == 11) cout << "30\n";
    else cout << "31\n";
}
