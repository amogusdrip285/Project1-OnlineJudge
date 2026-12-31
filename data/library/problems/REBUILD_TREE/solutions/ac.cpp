#include <bits/stdc++.h>
using namespace std;
using ll = long long;

vector<int> pre, in;
void walk(int p, int i, int size) {
    if (size == 0) return;
    int left = find(in.begin() + i, in.end(), pre[p]) - in.begin() - i;
    walk(p + 1, i, left);
    walk(p + 1 + left, i + left + 1, size - left - 1);
    cout << pre[p] << " ";
}
int main() {
    int n;
    cin >> n;
    pre.resize(n);
    in.resize(n);
    for (int& x : pre) cin >> x;
    for (int& x : in) cin >> x;
    walk(0, 0, n);
    cout << "\n";
}
