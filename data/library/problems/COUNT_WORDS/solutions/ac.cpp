#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    string line;
    getline(cin, line);
    int words = 0;
    char before = ' ';
    for (char c : line) {
        if (c != ' ' && before == ' ') words++;
        before = c;
    }
    cout << words << "\n";
}
