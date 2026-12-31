#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    vector<int> last;
    while (n--) {
        int x;
        cin >> x;
        auto it = lower_bound(last.begin(), last.end(), x);
        if (it == last.end()) last.push_back(x);
        else *it = x;
        cout << last.size() << " ";
    }
    cout << "\n";
}
