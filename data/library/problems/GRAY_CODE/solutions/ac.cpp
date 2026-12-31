#include <bits/stdc++.h>
using namespace std;
using ll = long long;

vector<string> patterns(int n) {
    if (n == 0) return {""};
    vector<string> half = patterns(n - 1), all;
    for (auto& p : half) all.push_back("0" + p);
    reverse(half.begin(), half.end());
    for (auto& p : half) all.push_back("1" + p);
    return all;
}

int main() {
    int n;
    cin >> n;
    for (auto& p : patterns(n)) cout << p << "\n";
}
