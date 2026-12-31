#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    int a, b;
    cin >> a >> b;
    vector<int> dist(20001, -1);
    queue<int> todo;
    todo.push(a);
    dist[a] = 0;
    while (dist[b] == -1) {
        int x = todo.front();
        todo.pop();
        for (int y : {2 * x, x - 1})
            if (y > 0 && y <= 20000 && dist[y] == -1) dist[y] = dist[x] + 1, todo.push(y);
    }
    cout << dist[b] << "\n";
}
