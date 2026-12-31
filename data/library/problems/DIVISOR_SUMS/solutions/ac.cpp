#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    const int N = 1000000;
    vector<int> sum(N + 1);
    for (int d = 1; d <= N; d++)
        for (int x = d; x <= N; x += d) sum[x] += d;
    int q, x;
    cin >> q;
    while (cin >> x) cout << sum[x] << "\n";
}
