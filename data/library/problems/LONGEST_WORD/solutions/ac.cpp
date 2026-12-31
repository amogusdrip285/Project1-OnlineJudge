#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    string word, longest;
    while (cin >> word)
        if (word.size() > longest.size()) longest = word;
    cout << longest << " " << longest.size() << "\n";
}
