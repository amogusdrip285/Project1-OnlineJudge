#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    int k;
    string s;
    cin >> k >> s;
    // The codes of all k letters add up to 0, so a full set of letters changes nothing.
    mt19937_64 random(20240608);
    vector<uint64_t> code(k);
    for (int i = 1; i < k; i++) code[i] = random(), code[0] -= code[i];
    vector<uint64_t> sums{0};
    for (char c : s) sums.push_back(sums.back() + code[c - 'a']);
    sort(sums.begin(), sums.end());
    ll count = 0, same = 0;
    for (size_t i = 1; i < sums.size(); i++) {
        same = sums[i] == sums[i - 1] ? same + 1 : 0;
        count += same;
    }
    cout << count << "\n";
}
