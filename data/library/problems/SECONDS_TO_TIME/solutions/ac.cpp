#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    int s;
    cin >> s;
    printf("%d:%02d:%02d\n", s / 3600, s / 60 % 60, s % 60);
}
