#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    string s;
    cin >> s;
    ll value = 0;
    for (char c : s) value = 2 * value + (c - '0');
    cout << value << "\n";
}
