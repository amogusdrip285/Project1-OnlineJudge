#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    string a, b;
    cin >> a >> b;
    int n = a.size();
    string s = b + "#" + a + a;
    vector<int> border(s.size() + 1);
    for (int i = 1, k = 0; i < (int)s.size(); i++) {
        while (k > 0 && s[i] != s[k]) k = border[k];
        if (s[i] == s[k]) k++;
        border[i + 1] = k;
        if (k == n) {
            cout << i - 2 * n << "\n";
            return 0;
        }
    }
    cout << "-1\n";
}
