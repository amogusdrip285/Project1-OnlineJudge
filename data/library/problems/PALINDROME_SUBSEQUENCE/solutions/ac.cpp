#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    string s;
    cin >> s;
    int n = s.size();
    vector<vector<int>> best(n + 1, vector<int>(n + 1));
    for (int i = n - 1; i >= 0; i--)
        for (int j = i; j < n; j++) {
            if (i == j) best[i][j] = 1;
            else if (s[i] == s[j]) best[i][j] = 2 + (j > i + 1 ? best[i + 1][j - 1] : 0);
            else best[i][j] = max(best[i + 1][j], best[i][j - 1]);
        }
    cout << best[0][n - 1] << "\n";
}
