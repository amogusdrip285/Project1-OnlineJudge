#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    string s;
    cin >> s;
    vector<int> count(26);
    for (char c : s) count[c - 'a']++;
    for (int i = 0; i < (int)s.size(); i++)
        if (count[s[i] - 'a'] == 1) {
            cout << s[i] << " " << i + 1 << "\n";
            return 0;
        }
    cout << "-1\n";
}
