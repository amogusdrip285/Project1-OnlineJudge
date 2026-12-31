#include <bits/stdc++.h>
using namespace std;
using ll = long long;

vector<array<int, 2>> child;
vector<int> orders[3];

void visit(int x) {
    if (x == 0) return;
    orders[0].push_back(x);
    visit(child[x][0]);
    orders[1].push_back(x);
    visit(child[x][1]);
    orders[2].push_back(x);
}

int main() {
    int n;
    cin >> n;
    child.resize(n + 1);
    for (int i = 1; i <= n; i++) cin >> child[i][0] >> child[i][1];
    visit(1);
    for (auto& order : orders) {
        for (int x : order) cout << x << " ";
        cout << "\n";
    }
}
