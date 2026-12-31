#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    int h, m, k;
    cin >> h >> m >> k;
    int total = (h * 60 + m + k) % 1440;
    cout << total / 60 << " " << total % 60 << "\n";
}
