#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    int n, count = 0, highest = 0;
    cin >> n;
    vector<int> a(n);
    for (int& x : a) cin >> x;
    for (int i = 1; i + 1 < n; i++)
        if (a[i] > a[i - 1] && a[i] > a[i + 1]) {
            count++;
            highest = max(highest, a[i]);
        }
    cout << count << " " << highest << "\n";
}
