#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    string start, goal, s;
    int k;
    cin >> start >> goal >> k;
    map<string, int> dist;
    while (k--) cin >> s, dist[s] = -1;
    queue<string> todo;
    todo.push(start);
    dist[start] = 0;
    while (!todo.empty() && !dist.count(goal)) {
        s = todo.front();
        todo.pop();
        int d = dist[s];
        for (char& c : s) {
            char old = c;
            for (int step : {1, 9}) {
                c = '0' + (old - '0' + step) % 10;
                if (!dist.count(s)) dist[s] = d + 1, todo.push(s);
            }
            c = old;
        }
    }
    cout << (dist.count(goal) ? dist[goal] : -1) << "\n";
}
