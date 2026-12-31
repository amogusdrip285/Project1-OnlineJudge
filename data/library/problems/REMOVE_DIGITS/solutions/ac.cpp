#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    string number, kept;
    int k;
    cin >> number >> k;
    for (char digit : number) {
        while (k > 0 && !kept.empty() && kept.back() > digit) kept.pop_back(), k--;
        kept.push_back(digit);
    }
    kept.resize(kept.size() - k);
    size_t start = kept.find_first_not_of('0');
    cout << (start == string::npos ? "0" : kept.substr(start)) << "\n";
}
