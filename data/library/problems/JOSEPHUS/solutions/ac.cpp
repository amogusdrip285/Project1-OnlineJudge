// Plays the game, finding the next person with a Fenwick tree.
#include <iostream>
#include <vector>

int main() {
    int n;
    long long k;
    std::cin >> n >> k;
    std::vector<int> tree(n + 1);
    for (int i = 1; i <= n; i++) tree[i] = i & -i;
    int top = 1;
    while (top * 2 <= n) top *= 2;
    long long at = 0;
    int person = 1;
    for (int left = n; left >= 1; left--) {
        at = (at + k - 1) % left;
        int need = int(at) + 1;
        person = 0;
        for (int step = top; step; step /= 2)
            if (person + step <= n && tree[person + step] < need) {
                person += step;
                need -= tree[person];
            }
        person++;
        for (int i = person; i <= n; i += i & -i) tree[i]--;
    }
    std::cout << person << "\n";
}
