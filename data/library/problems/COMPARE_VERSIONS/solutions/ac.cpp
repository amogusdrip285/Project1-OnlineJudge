#include <bits/stdc++.h>
using namespace std;
using ll = long long;

vector<int> parts(const string& s) {
    vector<int> result;
    stringstream in(s);
    string part;
    while (getline(in, part, '.')) result.push_back(stoi(part));
    result.resize(50);
    return result;
}

int main() {
    string a, b;
    cin >> a >> b;
    vector<int> x = parts(a), y = parts(b);
    cout << (x < y ? "<" : x > y ? ">" : "=") << "\n";
}
