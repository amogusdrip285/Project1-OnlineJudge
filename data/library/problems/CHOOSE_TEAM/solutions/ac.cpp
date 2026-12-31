#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int n, k;
vector<int> team;
void choose(int from) {
    if ((int)team.size() == k) {
        for (int x : team) cout << x << " ";
        cout << "\n";
        return;
    }
    for (int x = from; x <= n; x++) {
        team.push_back(x);
        choose(x + 1);
        team.pop_back();
    }
}
int main() {
    cin >> n >> k;
    choose(1);
}
