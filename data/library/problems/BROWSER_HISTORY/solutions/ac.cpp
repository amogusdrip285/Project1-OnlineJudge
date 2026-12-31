#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int q;
    cin >> q;
    vector<string> behind, ahead;
    string page = "home", command;
    while (q--) {
        cin >> command;
        if (command == "visit") {
            behind.push_back(page);
            ahead.clear();
            cin >> page;
        } else {
            auto& from = command == "back" ? behind : ahead;
            auto& to = command == "back" ? ahead : behind;
            if (!from.empty()) {
                to.push_back(page);
                page = from.back();
                from.pop_back();
            }
        }
        cout << page << "\n";
    }
}
