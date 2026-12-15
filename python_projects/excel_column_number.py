class Solution:
    def convertToTitle(self, columnNumber: int) -> str:
        
        result = ""
        
        while columnNumber > 0:
            
            columnNumber -= 1
            
            remainder = columnNumber % 26
            
            result = chr(remainder + ord('A')) + result
            
            columnNumber //= 26
            
        return result
    
if __name__ == "__main__":
    obj = Solution()
    
    columnNumber = int(input("Enter column number: "))
    
    result = obj.convertToTitle(columnNumber)
    
    print("Excel Column Title:", result)
