#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int n;
vector<vector<int>> drive;
vector<int> guest;
vector<bool> tried;

bool match(int a, int limit) {
    for (int h = 0; h < n; h++) {
        if (drive[a][h] > limit || tried[h]) continue;
        tried[h] = true;
        if (guest[h] == -1 || match(guest[h], limit)) {
            guest[h] = a;
            return true;
        }
    }
    return false;
}

bool possible(int limit) {
    guest.assign(n, -1);
    for (int a = 0; a < n; a++) {
        tried.assign(n, false);
        if (!match(a, limit)) return false;
    }
    return true;
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    cin >> n;
    drive.assign(n, vector<int>(n));
    for (auto& row : drive)
        for (int& x : row) cin >> x;
    int low = 1, high = 1000000000;
    while (low < high) {
        int middle = (low + high) / 2;
        if (possible(middle)) high = middle;
        else low = middle + 1;
    }
    cout << low << "\n";
}
