#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    int w, h;
    cin >> w >> h;
    for (int y = 0; y < h; y++) {
        for (int x = 0; x < w; x++) {
            bool edge = x == 0 || y == 0 || x == w - 1 || y == h - 1;
            cout << (edge ? '*' : ' ');
        }
        cout << "\n";
    }
}
