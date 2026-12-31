#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, m;
    cin >> n >> m;
    vector<int> wish(n), cookie(m);
    for (int& x : wish) cin >> x;
    for (int& x : cookie) cin >> x;
    sort(wish.begin(), wish.end());
    sort(cookie.begin(), cookie.end());
    int happy = 0;
    for (int size : cookie)
        if (happy < n && size >= wish[happy]) happy++;
    cout << happy << "\n";
}
