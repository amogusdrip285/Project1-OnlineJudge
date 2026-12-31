#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    int n, s;
    cin >> n >> s;
    vector<int> ways(s + 1);
    ways[0] = 1;
    while (n--) {
        int coin;
        cin >> coin;
        for (int x = coin; x <= s; x++) ways[x] = (ways[x] + ways[x - coin]) % 1000000007;
    }
    cout << ways[s] << "\n";
}
