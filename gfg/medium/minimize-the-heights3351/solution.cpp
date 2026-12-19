class Solution {
public:
    int getMinDiff(vector<int> &arr, int k) {
        int n = arr.size();
        if (n == 1) return 0;
        sort(arr.begin(), arr.end());

        int ans = arr[n - 1] - arr[0];
        int small = arr[0] + k;
        int big = arr[n - 1] - k;

        for (int i = 0; i < n - 1; i++) {
            int mn = min(small, arr[i + 1] - k);
            int mx = max(big, arr[i] + k);
            if (mn < 0) continue;  // height can't be negative
            ans = min(ans, mx - mn);
        }
        return ans;
    }
};