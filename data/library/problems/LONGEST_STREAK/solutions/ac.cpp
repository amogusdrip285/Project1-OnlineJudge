#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    int n, last = 0, streak = 0, best = 0;
    cin >> n;
    while (n--) {
        int x;
        cin >> x;
        streak = x == last ? streak + 1 : 1;
        last = x;
        best = max(best, streak);
    }
    cout << best << "\n";
}
