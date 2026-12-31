#include <iostream>
#include <vector>

std::vector<std::vector<int>> can;
std::vector<int> doer;
std::vector<bool> tried;

bool place(int person) {
    for (int task : can[person]) {
        if (tried[task]) continue;
        tried[task] = true;
        if (!doer[task] || place(doer[task])) {
            doer[task] = person;
            return true;
        }
    }
    return false;
}

int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);
    int n, m, k;
    std::cin >> n >> m >> k;
    can.resize(n + 1);
    doer.resize(m + 1);
    while (k--) {
        int a, b;
        std::cin >> a >> b;
        can[a].push_back(b);
    }
    int done = 0;
    for (int person = 1; person <= n; person++) {
        tried.assign(m + 1, false);
        done += place(person);
    }
    std::cout << done << "\n";
}
