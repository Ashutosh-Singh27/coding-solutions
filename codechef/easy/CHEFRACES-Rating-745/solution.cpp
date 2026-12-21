#include <bits/stdc++.h>
using namespace std;

int main() {
    int t;
    cin >> t;
    while (t--) {
        int a, b, c, d;
        cin >> a >> b >> c >> d;
        int ans = 0;
        if (a != c && a != d) ans++;
        if (b != c && b != d) ans++;
        cout << ans << "\n";
    }
    return 0;
}