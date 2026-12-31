#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    string s;
    cin >> s;
    ll before = 0, now = 1;
    char last = '0';
    for (char c : s) {
        ll next = 0;
        if (c != '0') next += now;
        if (last == '1' || (last == '2' && c <= '6')) next += before;
        before = now;
        now = next % 1000000007;
        last = c;
    }
    cout << now << "\n";
}
