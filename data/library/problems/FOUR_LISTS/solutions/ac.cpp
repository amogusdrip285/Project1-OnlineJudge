#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    int n;
    cin >> n;
    vector<vector<int>> a(4, vector<int>(n));
    for (auto& row : a)
        for (int& x : row) cin >> x;
    vector<int> left, right;
    for (int x : a[0])
        for (int y : a[1]) left.push_back(x + y);
    for (int x : a[2])
        for (int y : a[3]) right.push_back(-x - y);
    sort(left.begin(), left.end());
    sort(right.begin(), right.end());
    ll ways = 0;
    for (size_t i = 0, j = 0; i < left.size();) {
        size_t from = i, start;
        while (i < left.size() && left[i] == left[from]) i++;
        while (j < right.size() && right[j] < left[from]) j++;
        for (start = j; j < right.size() && right[j] == left[from];) j++;
        ways += ll(i - from) * ll(j - start);
    }
    cout << ways << "\n";
}
