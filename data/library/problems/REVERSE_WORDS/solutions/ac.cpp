#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    vector<string> words;
    for (string word; cin >> word;) words.push_back(word);
    for (size_t i = words.size(); i-- > 0;) cout << words[i] << " ";
    cout << "\n";
}
