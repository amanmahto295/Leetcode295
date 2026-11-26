class Solution {
public:
    bool canAliceWin(int n) {
        if(n<10){
            return false;
        }
        int x=10;
        int s=1;
        while(n>0){
            if(n-x>=x-1){
                s++;
                n=n-x;
                x=x-1;
            }
            else{
                if(s%2==0){
                    return false;
                }
                else{
                    return true;
                }
            }
        }
        return true;
        
    }
};