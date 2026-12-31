#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    string s;
    cin >> s;
    int n = s.size(), sum = n, best = 0;
    vector<int> first(2 * n + 1, -1);
    first[sum] = 0;
    for (int i = 1; i <= n; i++) {
        sum += s[i - 1] == 'B' ? 1 : -1;
        if (first[sum] == -1) first[sum] = i;
        best = max(best, i - first[sum]);
    }
    cout << best << "\n";
}
