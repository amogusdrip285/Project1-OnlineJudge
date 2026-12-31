#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    vector<int> change(1000002);
    while (n--) {
        int a, b;
        cin >> a >> b;
        change[a]++;
        change[b + 1]--;
    }
    int now = 0, best = 0, day = 0;
    for (int d = 1; d <= 1000000; d++) {
        now += change[d];
        if (now > best) best = now, day = d;
    }
    cout << best << " " << day << "\n";
}
