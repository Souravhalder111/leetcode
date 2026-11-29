class Solution:
    def checkDivisibility(self, n: int) -> bool:
        copied_num = n

        summ = 0
        prod = 1
         
        while(copied_num > 0):
            remainder = copied_num % 10

            summ += remainder
            prod *= remainder
            
            copied_num = copied_num // 10
        
        return n % (summ + prod) == 0