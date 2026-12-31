n, q = map(int, input().split())
salary = [0, *map(int, input().split())]
team = [[] for _ in range(n + 1)]
for _ in range(n - 1):
    a, b = map(int, input().split())
    team[a].append(b)
for _ in range(q):
    kind, v, *x = map(int, input().split())
    if kind == 1:
        salary[v] = x[0]
    else:
        people = [v]
        for a in people:
            people += team[a]
        print(sum(salary[a] for a in people))
