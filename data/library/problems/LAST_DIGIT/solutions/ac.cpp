#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    string a, b;
    cin >> a >> b;
    if (b == "0") {
        cout << "1\n";
        return 0;
    }
    int rest = 0;
    for (char c : b) rest = (rest * 10 + c - '0') % 4;
    int digit = 1;
    for (int i = 0; i < rest + 4; i++) digit = digit * (a.back() - '0') % 10;
    cout << digit << "\n";
}
