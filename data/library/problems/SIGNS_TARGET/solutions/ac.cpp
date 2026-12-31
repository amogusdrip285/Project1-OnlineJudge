#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int n, target;
int a[20];

int count_ways(int i, int sum) {
    if (i == n) return sum == target;
    return count_ways(i + 1, sum + a[i]) + count_ways(i + 1, sum - a[i]);
}

int main() {
    cin >> n >> target;
    for (int i = 0; i < n; i++) cin >> a[i];
    cout << count_ways(0, 0) << "\n";
}
