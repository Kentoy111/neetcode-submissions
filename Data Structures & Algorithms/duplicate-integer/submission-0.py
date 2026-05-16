class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        checklist1 = set()
        for item in nums:
            if item in checklist1:
                return True
            checklist1.add(item)   

        return False
        
