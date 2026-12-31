#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    string part;
    bool first = true;
    while (cin >> part) {
        for (char& c : part) c = tolower(c);
        part[0] = toupper(part[0]);
        cout << (first ? "" : " ") << part;
        first = false;
    }
    cout << "\n";
}
