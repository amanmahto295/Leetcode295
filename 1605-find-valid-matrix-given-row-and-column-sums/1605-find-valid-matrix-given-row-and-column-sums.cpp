class Solution {
public:
    vector<vector<int>> restoreMatrix(vector<int>& rowSum, vector<int>& colSum) {
        int i=0;//row
        int j=0;//col
        
        int n=rowSum.size();
        int m=colSum.size();
        vector<vector<int>> result(n, vector<int>(m, 0));
        int mini=0;
        while(i<n && j<m){
            mini=min(rowSum[i],colSum[j]);
            result[i][j]=mini;
            rowSum[i]=rowSum[i]-mini;
            colSum[j]=colSum[j]-mini;
            if(rowSum[i]==0){
                i+=1;
            }
            else{
                j+=1;

            }

        }
        return result;
        
    }
};