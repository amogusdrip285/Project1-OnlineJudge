#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, size = 1;
    cin >> n;
    vector<int> card(n);
    for (int& x : card) cin >> x;
    while (size < n) size *= 2;
    vector<int> left(2 * size);
    for (int i = 0; i < n; i++) left[size + i] = 1;
    for (int i = size - 1; i > 0; i--) left[i] = left[2 * i] + left[2 * i + 1];
    while (n--) {
        int k, node = 1;
        cin >> k;
        while (true) {
            left[node]--;
            if (node >= size) break;
            node *= 2;
            if (left[node] < k) k -= left[node++];
        }
        cout << card[node - size] << " ";
    }
    cout << "\n";
}
