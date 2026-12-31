#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    mt19937_64 random(20240607);
    int n;
    cin >> n;
    map<int, unsigned long long> code;
    map<unsigned long long, int> seen{{0, 1}};
    unsigned long long prefix = 0;
    ll good = 0;
    while (n--) {
        int colour;
        cin >> colour;
        if (!code.count(colour)) code[colour] = random();
        prefix ^= code[colour];
        good += seen[prefix]++;
    }
    cout << good << "\n";
}
