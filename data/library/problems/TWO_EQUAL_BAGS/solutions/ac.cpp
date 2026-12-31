#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    int n, total = 0;
    cin >> n;
    vector<bool> possible(100001);
    possible[0] = true;
    while (n--) {
        int w;
        cin >> w;
        for (int s = total; s >= 0; s--)
            if (possible[s]) possible[s + w] = true;
        total += w;
    }
    int best = total;
    for (int s = 0; s <= total; s++)
        if (possible[s]) best = min(best, abs(total - 2 * s));
    cout << best << "\n";
}
