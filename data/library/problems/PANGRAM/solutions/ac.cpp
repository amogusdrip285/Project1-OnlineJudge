#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    string line, missing;
    getline(cin, line);
    for (char& c : line) c = tolower(c);
    for (char c = 'a'; c <= 'z'; c++)
        if (line.find(c) == string::npos) missing += c;
    cout << (missing.empty() ? "YES" : missing) << "\n";
}
