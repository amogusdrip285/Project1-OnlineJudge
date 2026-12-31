#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    string n;
    int m;
    cin >> n >> m;
    sort(n.rbegin(), n.rend());
    do {
        if (stoi(n) % m == 0 && (n[0] != '0' || n.size() == 1)) {
            cout << n << "\n";
            return 0;
        }
    } while (prev_permutation(n.begin(), n.end()));
    cout << "-1\n";
}
