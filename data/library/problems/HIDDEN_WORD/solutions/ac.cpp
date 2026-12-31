#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    string text, word;
    int q;
    cin >> text >> q;
    while (q--) {
        cin >> word;
        size_t i = 0;
        for (char c : text)
            if (i < word.size() && word[i] == c) i++;
        cout << (i == word.size() ? "YES" : "NO") << "\n";
    }
}
