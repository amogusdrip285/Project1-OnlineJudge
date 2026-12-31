#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    map<int, int> change;
    while (n--) {
        int a, b;
        cin >> a >> b;
        change[a]++;
        change[b + 1]--;
    }
    int guests = 0, best = 0, day = 0;
    for (auto [d, c] : change) {
        guests += c;
        if (guests > best) best = guests, day = d;
    }
    cout << day << " " << best << "\n";
}
