#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    int n;
    cin >> n;
    queue<pair<int, int>> line;
    for (int i = 0; i < n; i++) {
        int tickets;
        cin >> tickets;
        line.push({i, tickets});
    }
    vector<int> done(n);
    for (int minute = 1; !line.empty(); minute++) {
        auto [person, tickets] = line.front();
        line.pop();
        if (tickets == 1) done[person] = minute;
        else line.push({person, tickets - 1});
    }
    for (int minute : done) cout << minute << " ";
    cout << "\n";
}
