#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    int n, own = 0;
    cin >> n;
    vector<int> child(n + 1);
    for (int i = 1; i <= n; i++) {
        int chair;
        cin >> chair;
        child[chair] = i;
        own += chair == i;
    }
    for (int i = 1; i <= n; i++) cout << child[i] << " ";
    cout << "\n" << own << "\n";
}
