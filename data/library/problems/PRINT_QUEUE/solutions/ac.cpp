#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    int n, p;
    cin >> n >> p;
    queue<pair<int, int>> line;
    priority_queue<int> priorities;
    for (int i = 1; i <= n; i++) {
        int x;
        cin >> x;
        line.push({x, i});
        priorities.push(x);
    }
    for (int minutes = 0;;) {
        auto [x, i] = line.front();
        line.pop();
        if (x < priorities.top()) {
            line.push({x, i});
            continue;
        }
        minutes++;
        priorities.pop();
        if (i == p) {
            cout << minutes << "\n";
            return 0;
        }
    }
}
