#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    int n, x, count[11] = {};
    cin >> n;
    while (cin >> x) count[x]++;
    for (int i = 0; i <= 10; i++)
        if (count[i]) cout << i << " " << count[i] << "\n";
}
