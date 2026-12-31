#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    int n, best = 0;
    cin >> n;
    vector<int> count(1001);
    while (n--) {
        int x;
        cin >> x;
        count[x]++;
    }
    for (int x = 0; x <= 1000; x++)
        if (count[x] > count[best]) best = x;
    cout << best << " " << count[best] << "\n";
}
