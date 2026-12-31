#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    int n;
    cin >> n;
    ll a = 0, b = 1;
    while (n--) {
        cout << a << " ";
        ll next = a + b;
        a = b;
        b = next;
    }
    cout << "\n";
}
