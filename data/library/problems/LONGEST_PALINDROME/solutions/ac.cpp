#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    string s, t = "|";
    cin >> s;
    for (char c : s) t += c, t += '|';
    int n = t.size(), centre = 0, best = 0;
    vector<int> radius(n);
    for (int i = 0; i < n; i++) {
        int right = centre + radius[centre];
        if (i < right) radius[i] = min(right - i, radius[2 * centre - i]);
        while (i - radius[i] > 0 && i + radius[i] + 1 < n && t[i - radius[i] - 1] == t[i + radius[i] + 1]) radius[i]++;
        if (i + radius[i] > right) centre = i;
        if (radius[i] > radius[best]) best = i;
    }
    cout << s.substr((best - radius[best]) / 2, radius[best]) << "\n";
}
