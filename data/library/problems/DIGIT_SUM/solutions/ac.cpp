#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ll n;
    cin >> n;
    int sum = 0;
    for (; n > 0; n /= 10) sum += n % 10;
    cout << sum << "\n";
}
