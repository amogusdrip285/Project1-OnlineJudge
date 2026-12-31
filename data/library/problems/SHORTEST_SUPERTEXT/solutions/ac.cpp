#include <bits/stdc++.h>
using namespace std;
using ll = long long;

bool better(const string& a, const string& b) { return b.empty() || a.size() < b.size() || (a.size() == b.size() && a < b); }

int main() {
    int n;
    cin >> n;
    vector<string> words(n);
    for (string& w : words) cin >> w;
    vector<vector<int>> overlap(n, vector<int>(n));
    for (int i = 0; i < n; i++)
        for (int j = 0; j < n; j++)
            for (int k = 1; i != j && k < (int)min(words[i].size(), words[j].size()); k++)
                if (words[i].substr(words[i].size() - k) == words[j].substr(0, k)) overlap[i][j] = k;
    // best[set][i]: shortest text with the words of the set that begins with word i
    vector<vector<string>> best(1 << n, vector<string>(n));
    for (int i = 0; i < n; i++) best[1 << i][i] = words[i];
    for (int set = 1; set < 1 << n; set++)
        for (int j = 0; j < n; j++) {
            if (best[set][j].empty()) continue;
            for (int i = 0; i < n; i++) {
                if (set >> i & 1) continue;
                string text = words[i] + best[set][j].substr(overlap[i][j]);
                string& old = best[set | 1 << i][i];
                if (better(text, old)) old = text;
            }
        }
    string answer;
    for (string& text : best.back())
        if (better(text, answer)) answer = text;
    cout << answer << "\n";
}
