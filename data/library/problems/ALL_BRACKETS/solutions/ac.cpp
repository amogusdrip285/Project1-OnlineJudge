#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int n;
void build(string row, int open, int closed) {
    if (closed == n) {
        cout << row << "\n";
        return;
    }
    if (open < n) build(row + "(", open + 1, closed);
    if (closed < open) build(row + ")", open, closed + 1);
}
int main() {
    cin >> n;
    build("", 0, 0);
}
