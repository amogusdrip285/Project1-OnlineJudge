#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    vector<pair<int, int>> higher;  // price, day
    for (int day = 1; day <= n; day++) {
        int price;
        cin >> price;
        while (!higher.empty() && higher.back().first <= price) higher.pop_back();
        cout << day - (higher.empty() ? 0 : higher.back().second) << " ";
        higher.push_back({price, day});
    }
    cout << "\n";
}
