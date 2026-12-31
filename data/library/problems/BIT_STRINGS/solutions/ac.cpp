#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int n;
string row;

void extend() {
    if ((int)row.size() == n) {
        cout << row << "\n";
        return;
    }
    for (char c : {'0', '1'}) {
        if (c == '1' && !row.empty() && row.back() == '1') continue;
        row.push_back(c);
        extend();
        row.pop_back();
    }
}

int main() {
    cin >> n;
    extend();
}
