class Solution:
    def secondHighestSalary(self, salaries: list[int]) -> int | None:
        
        unique_salaries = list(set(salaries))
        
        unique_salaries.sort(reverse=True)
        
        if len(unique_salaries) < 2:
            return None
        return unique_salaries[1]
    
if __name__ == "__main__":
    
    obj = Solution()
    
    salaries = list(map(int, input("Enter salaries: ").split()))
    
    result = obj.secondHighestSalary(salaries)
    
    print("Second Highest Salary:", result)
