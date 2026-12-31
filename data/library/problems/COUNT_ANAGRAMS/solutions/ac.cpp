#include <bits/stdc++.h>
using namespace std;
using ll = long long;

const ll P = 1000000007;
int main() {
    string s;
    cin >> s;
    ll all = 1, same = 1, power = P - 2;
    array<int, 26> count{};
    for (size_t i = 0; i < s.size(); i++) {
        all = all * (i + 1) % P;
        same = same * ++count[s[i] - 'a'] % P;
    }
    for (; power > 0; power /= 2, same = same * same % P)
        if (power % 2) all = all * same % P;
    cout << all << "\n";
}
