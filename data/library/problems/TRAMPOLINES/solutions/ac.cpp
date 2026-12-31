#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    const int SIZE = 220;
    int n, q;
    cin >> n >> q;
    vector<int> a(n), jumps(n), lands(n);
    for (int& x : a) cin >> x;
    auto refresh = [&](int i) {  // place i and those before it in the block
        int block = i / SIZE, end = min(n, (block + 1) * SIZE);
        for (; i >= block * SIZE; i--) {
            int to = i + a[i];
            if (to >= end) jumps[i] = 1, lands[i] = to;
            else jumps[i] = jumps[to] + 1, lands[i] = lands[to];
        }
    };
    for (int end = n; end > 0; end = (end - 1) / SIZE * SIZE) refresh(end - 1);
    while (q--) {
        int kind, i;
        cin >> kind >> i;
        i--;
        if (kind == 1) {
            cin >> a[i];
            refresh(i);
        } else {
            int total = 0;
            for (; i < n; i = lands[i]) total += jumps[i];
            cout << total << "\n";
        }
    }
}
