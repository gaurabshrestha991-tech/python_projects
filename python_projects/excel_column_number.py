class Solution:
    def titleToNumber(self, columnTitle: str) -> int:
        
        result = 0
        
        for char in columnTitle:
            
            value = ord(char) - ord('A') + 1
            
            result = result * 26 + value
            
        return result
    
if __name__ == "__main__":
    
    obj = Solution()
    
    columnTitle = input("Enter Excel column title: ")
    
    result = obj.titleToNumber(columnTitle)
    
    print("Excel Column Number:", result)
