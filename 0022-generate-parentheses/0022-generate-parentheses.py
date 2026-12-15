class Solution:
    def generateParenthesis(self, n: int) -> list[str]:
        res= []
        def backtrack( o , c , p):
            if n+n == len(p):
                res.append(p)
                return 


            if o < n:
                backtrack(o+1 , c , p + "(")
            if c < o:
                backtrack(o , c+1 , p + ")")




        backtrack(0 , 0 , "")
        return res
