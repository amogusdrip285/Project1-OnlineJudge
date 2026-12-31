#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    string s;
    cin >> s;
    string reversed(s.rbegin(), s.rend()), t = reversed + "#" + s;
    vector<int> border(t.size() + 1);
    for (int i = 1, k = 0; i < (int)t.size(); i++) {
        while (k > 0 && t[i] != t[k]) k = border[k];
        if (t[i] == t[k]) k++;
        border[i + 1] = k;
    }
    cout << s << reversed.substr(border[t.size()]) << "\n";
}
