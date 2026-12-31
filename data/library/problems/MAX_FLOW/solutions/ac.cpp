#include <algorithm>
#include <iostream>
#include <vector>

struct Pipe {
    int to;
    long long left;
};
std::vector<Pipe> pipes;  // pipe i ^ 1 is the way back of pipe i
std::vector<std::vector<int>> from;
std::vector<int> level;
std::vector<size_t> next_pipe;

long long push(int a, int goal, long long amount) {
    if (a == goal) return amount;
    for (size_t &k = next_pipe[a]; k < from[a].size(); k++) {
        int i = from[a][k], b = pipes[i].to;
        if (level[b] != level[a] + 1 || pipes[i].left == 0) continue;
        long long sent = push(b, goal, std::min(amount, pipes[i].left));
        if (sent) {
            pipes[i].left -= sent;
            pipes[i ^ 1].left += sent;
            return sent;
        }
    }
    return 0;
}

int main() {
    int n, m;
    std::cin >> n >> m;
    from.resize(n + 1);
    while (m--) {
        int a, b, c;
        std::cin >> a >> b >> c;
        from[a].push_back((int)pipes.size());
        pipes.push_back({b, c});
        from[b].push_back((int)pipes.size());
        pipes.push_back({a, 0});
    }
    long long total = 0;
    while (true) {
        level.assign(n + 1, -1);
        level[1] = 0;
        std::vector<int> order = {1};
        for (size_t k = 0; k < order.size(); k++)
            for (int i : from[order[k]])
                if (pipes[i].left && level[pipes[i].to] < 0) {
                    level[pipes[i].to] = level[order[k]] + 1;
                    order.push_back(pipes[i].to);
                }
        if (level[n] < 0) break;
        next_pipe.assign(n + 1, 0);
        while (long long sent = push(1, n, 4e18)) total += sent;
    }
    std::cout << total << "\n";
}
