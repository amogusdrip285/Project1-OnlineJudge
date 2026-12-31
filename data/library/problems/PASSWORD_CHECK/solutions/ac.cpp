#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    string s;
    cin >> s;
    bool small = false, capital = false, digit = false, other = false;
    for (char c : s) {
        if (c >= 'a' && c <= 'z') small = true;
        else if (c >= 'A' && c <= 'Z') capital = true;
        else if (c >= '0' && c <= '9') digit = true;
        else other = true;
    }
    int broken = !small + !capital + !digit + !other + (s.size() < 8);
    if (broken == 0) cout << "STRONG\n";
    else cout << broken << "\n";
}
