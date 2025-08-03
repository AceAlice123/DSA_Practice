
package recursion;
import java.util.Arrays;
public class Solution {
    private int[] memo;
    public int fib(int n) {
        memo=new int[n+1];
        Arrays.fill(memo,-1);
        return fibr(n);
    }
    public int fibr(int n) {
        if(n<2) return n;
        //check in memo
        if (memo[n]==-1) memo[n]=fibr(n-1)+fibr(n-2);
        return memo[n];        
    }
}
