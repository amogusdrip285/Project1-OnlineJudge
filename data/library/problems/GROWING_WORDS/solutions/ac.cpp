#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    int n, best = 0;
    cin >> n;
    vector<string> words(n);
    for (string& w : words) cin >> w;
    sort(words.begin(), words.end(), [](auto& a, auto& b) { return a.size() < b.size(); });
    unordered_map<string, int> chain;
    for (string& w : words) {
        int longest = 0;
        for (size_t i = 0; i < w.size(); i++) {
            auto it = chain.find(w.substr(0, i) + w.substr(i + 1));
            if (it != chain.end()) longest = max(longest, it->second);
        }
        chain[w] = longest + 1;
        best = max(best, longest + 1);
    }
    cout << best << "\n";
}
