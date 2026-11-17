class Solution {
public:
    int minProcessingTime(vector<int>& processorTime, vector<int>& tasks) {
        int n = tasks.size();
        int maxi = 0;

        sort(tasks.begin(), tasks.end());
        sort(processorTime.begin(), processorTime.end());

        int q = 0;
        int m = 0;

        for (int i = 0; i < n; i++) {
            m++;

            maxi = max(maxi, tasks[n - 1 - i] + processorTime[q]);

            if (m == 4) {
                m = 0;
                q++;
            }
        }

        return maxi;
    }
};