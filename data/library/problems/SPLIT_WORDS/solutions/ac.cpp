#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    string s;
    int n;
    cin >> s >> n;
    set<string> words;
    for (string w; cin >> w;) words.insert(w);
    vector<ll> ways(s.size() + 1);
    ways[0] = 1;
    for (size_t end = 1; end <= s.size(); end++)
        for (size_t size = 1; size <= min<size_t>(end, 20); size++)
            if (ways[end - size] && words.count(s.substr(end - size, size)))
                ways[end] = (ways[end] + ways[end - size]) % 1000000007;
    cout << ways[s.size()] << "\n";
}
