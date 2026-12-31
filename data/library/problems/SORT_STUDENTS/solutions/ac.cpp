#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    int n;
    cin >> n;
    vector<pair<int, string>> students(n);
    for (auto& [points, name] : students) {
        cin >> name >> points;
        points = -points;
    }
    sort(students.begin(), students.end());
    for (auto& [points, name] : students) cout << name << "\n";
}
