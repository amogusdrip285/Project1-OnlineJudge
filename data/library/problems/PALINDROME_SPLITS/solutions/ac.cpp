#include <bits/stdc++.h>
using namespace std;
using ll = long long;

string s;
vector<string> pieces, answers;

void cut(size_t start) {
    if (start == s.size()) {
        string line = pieces[0];
        for (size_t i = 1; i < pieces.size(); i++) line += "|" + pieces[i];
        answers.push_back(line);
        return;
    }
    for (size_t size = 1; start + size <= s.size(); size++) {
        string piece = s.substr(start, size);
        if (piece != string(piece.rbegin(), piece.rend())) continue;
        pieces.push_back(piece);
        cut(start + size);
        pieces.pop_back();
    }
}

int main() {
    cin >> s;
    cut(0);
    cout << answers.size() << "\n";
    for (auto& line : answers) cout << line << "\n";
}
