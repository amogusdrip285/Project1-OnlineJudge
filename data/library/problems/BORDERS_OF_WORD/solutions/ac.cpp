#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    string s;
    cin >> s;
    int n = s.size();
    vector<int> border(n + 1);
    for (int i = 1, k = 0; i < n; i++) {
        while (k > 0 && s[i] != s[k]) k = border[k];
        if (s[i] == s[k]) k++;
        border[i + 1] = k;
    }
    vector<int> lengths;
    for (int k = border[n]; k > 0; k = border[k]) lengths.push_back(k);
    cout << lengths.size() << "\n";
    for (int i = lengths.size() - 1; i >= 0; i--) cout << lengths[i] << " ";
    cout << "\n";
}
