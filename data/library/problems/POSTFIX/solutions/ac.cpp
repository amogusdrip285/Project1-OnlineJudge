#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    stack<ll> numbers;
    for (string token; cin >> token;) {
        if (token == "+" || token == "-" || token == "*") {
            ll b = numbers.top();
            numbers.pop();
            ll a = numbers.top();
            numbers.pop();
            numbers.push(token == "+" ? a + b : token == "-" ? a - b : a * b);
        } else {
            numbers.push(stoll(token));
        }
    }
    cout << numbers.top() << "\n";
}
