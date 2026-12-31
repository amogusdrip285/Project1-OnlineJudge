#include <bits/stdc++.h>
using namespace std;
using ll = long long;

vector<int> parts;
void split(int rest, int largest) {
    if (rest == 0) {
        for (int x : parts) cout << x << " ";
        cout << "\n";
        return;
    }
    for (int x = min(rest, largest); x >= 1; x--) {
        parts.push_back(x);
        split(rest - x, x);
        parts.pop_back();
    }
}
int main() {
    int n;
    cin >> n;
    split(n, n);
}
