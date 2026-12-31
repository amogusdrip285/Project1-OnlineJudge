#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    string a, b;
    cin >> a >> b;
    vector<int> common(b.size() + 1);
    int longest = 0;
    string best = "-1";
    for (int i = 1; i <= (int)a.size(); i++)
        for (int j = b.size(); j > 0; j--) {
            common[j] = a[i - 1] == b[j - 1] ? common[j - 1] + 1 : 0;
            if (common[j] == 0 || common[j] < longest) continue;
            string part = a.substr(i - common[j], common[j]);
            if (common[j] > longest || part < best) best = part;
            longest = common[j];
        }
    cout << best << "\n";
}
