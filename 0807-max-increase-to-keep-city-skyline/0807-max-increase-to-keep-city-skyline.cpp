class Solution {
public:
    int maxIncreaseKeepingSkyline(vector<vector<int>>& grid) {
        int n=grid.size();
        int m=grid[0].size();
        vector<int> row;
        vector<int> col;
        for(int i=0;i<n;i++){
            int maxi=0;
            for(int j=0;j<m;j++){
                maxi=max(maxi,grid[i][j]);
            }
            row.push_back(maxi);
        }
        for(int j=0;j<m;j++){
            int maxi=0;
            for(int i=0;i<n;i++){
                maxi=max(maxi,grid[i][j]);
            }
            col.push_back(maxi);
        }
        int mini=0;
        int diff=0;
        int total=0;
        for(int i=0;i<row.size();i++){
            for(int j=0;j<col.size();j++){
                mini=min(row[i],col[j]);
                diff=mini-grid[i][j];
                total+=diff;
            }
        }
        return total;
        
    }
};