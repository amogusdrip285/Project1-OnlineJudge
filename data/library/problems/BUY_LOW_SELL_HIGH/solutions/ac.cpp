#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    int n, cheapest = INT_MAX, best = 0;
    cin >> n;
    while (n--) {
        int price;
        cin >> price;
        cheapest = min(cheapest, price);
        best = max(best, price - cheapest);
    }
    cout << best << "\n";
}
