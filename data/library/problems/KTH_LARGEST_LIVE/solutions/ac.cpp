#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, k;
    cin >> n >> k;
    priority_queue<int, vector<int>, greater<int>> best;
    while (n--) {
        int score;
        cin >> score;
        best.push(score);
        if ((int)best.size() > k) best.pop();
        cout << ((int)best.size() < k ? -1 : best.top()) << " ";
    }
    cout << "\n";
}
