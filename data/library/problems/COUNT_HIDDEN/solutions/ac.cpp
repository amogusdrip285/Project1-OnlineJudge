#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    string s, t;
    cin >> s >> t;
    vector<int> ways(t.size() + 1);
    ways[0] = 1;
    for (char c : s)
        for (int j = t.size(); j > 0; j--)
            if (t[j - 1] == c) ways[j] = (ways[j] + ways[j - 1]) % 1000000007;
    cout << ways[t.size()] << "\n";
}
