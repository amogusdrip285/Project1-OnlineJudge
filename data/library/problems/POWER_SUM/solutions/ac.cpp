#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    int t;
    cin >> t;
    while (t--) {
        ll a, n, m;
        cin >> a >> n >> m;
        ll sum = 0, power = 1 % m, blockSum = 1 % m, block = a % m;
        for (; n > 0; n /= 2) {
            if (n % 2) {
                sum = (sum + power * blockSum) % m;
                power = power * block % m;
            }
            blockSum = (blockSum + block * blockSum) % m;
            block = block * block % m;
        }
        cout << sum << "\n";
    }
}
