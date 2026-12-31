#include <bits/stdc++.h>
using namespace std;
using ll = long long;

struct Event {
    int l, r, k, id;  // question, or (id = -1) a number k at place l, r = 1 appears, r = -1 disappears
};

int n;
vector<int> tree, answer;

void solve(vector<Event>& events, int low, int high) {
    if (events.empty()) return;
    if (low == high) {
        for (Event& e : events)
            if (e.id >= 0) answer[e.id] = low;
        return;
    }
    int middle = low + (high - low) / 2;
    auto add = [](int i, int x) {
        for (; i <= n; i += i & -i) tree[i] += x;
    };
    auto up_to = [](int i) {
        int sum = 0;
        for (; i > 0; i -= i & -i) sum += tree[i];
        return sum;
    };
    vector<Event> small, large;
    for (Event e : events) {
        if (e.id == -1) {
            if (e.k <= middle) add(e.l, e.r), small.push_back(e);
            else large.push_back(e);
        } else {
            int count = up_to(e.r) - up_to(e.l - 1);
            if (e.k <= count) small.push_back(e);
            else e.k -= count, large.push_back(e);
        }
    }
    for (Event& e : small)
        if (e.id == -1) add(e.l, -e.r);
    vector<Event>().swap(events);
    solve(small, low, middle);
    solve(large, middle + 1, high);
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int q;
    cin >> n >> q;
    vector<int> a(n + 1);
    vector<Event> events;
    for (int i = 1; i <= n; i++) cin >> a[i], events.push_back({i, 1, a[i], -1});
    while (q--) {
        int kind, l, r, k;
        cin >> kind >> l >> r;
        if (kind == 1) {
            events.push_back({l, -1, a[l], -1});
            events.push_back({l, 1, a[l] = r, -1});
        } else {
            cin >> k;
            events.push_back({l, r, k, (int)answer.size()});
            answer.push_back(0);
        }
    }
    tree.resize(n + 1);
    solve(events, 0, 1000000000);
    for (int x : answer) cout << x << "\n";
}
