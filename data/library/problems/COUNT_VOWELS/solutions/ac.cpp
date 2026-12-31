#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    string line;
    getline(cin, line);
    int count = 0;
    for (char c : line) count += string("aeiouAEIOU").find(c) != string::npos;
    cout << count << "\n";
}
