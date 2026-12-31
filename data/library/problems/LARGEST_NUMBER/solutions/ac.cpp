#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    int n;
    cin >> n;
    vector<string> a(n);
    for (string& s : a) cin >> s;
    sort(a.begin(), a.end(), [](const string& x, const string& y) { return x + y > y + x; });
    if (a[0] == "0") cout << "0";
    else
        for (string& s : a) cout << s;
    cout << "\n";
}
