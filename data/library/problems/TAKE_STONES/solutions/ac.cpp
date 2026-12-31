#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    int n, k;
    cin >> n >> k;
    vector<int> moves(k);
    for (int& x : moves) cin >> x;
    string wins = "L";
    for (int i = 1; i <= n; i++) {
        bool win = false;
        for (int x : moves) win |= x <= i && wins[i - x] == 'L';
        wins += win ? 'W' : 'L';
    }
    cout << wins.substr(1) << "\n";
}
