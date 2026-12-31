#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    string s;
    cin >> s;
    sort(s.begin(), s.end());
    vector<string> all;
    do all.push_back(s);
    while (next_permutation(s.begin(), s.end()));
    cout << all.size() << "\n";
    for (string& x : all) cout << x << "\n";
}
