#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    int n;
    cin >> n;
    vector<int> p(n + 1), power(n + 1);
    for (int i = 1; i <= n; i++) cin >> p[i];
    vector<bool> seen(n + 1);
    for (int i = 1; i <= n; i++) {
        int length = 0;
        for (int x = i; !seen[x]; x = p[x]) seen[x] = true, length++;
        for (int q = 2; q * q <= length; q++) {
            int count = 0;
            while (length % q == 0) length /= q, count++;
            power[q] = max(power[q], count);
        }
        if (length > 1) power[length] = max(power[length], 1);
    }
    ll answer = 1;
    for (int q = 2; q <= n; q++)
        while (power[q]--) answer = answer * q % 1000000007;
    cout << answer << "\n";
}
