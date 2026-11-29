class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        wordMap = {}
        res = []
        
        for s in strs:
            key = "".join(sorted(s))        
            if key not in wordMap:
                wordMap[key] = []
        
            wordMap[key].append(s) 
        
        for word in wordMap:
            res.append(wordMap[word])
        
        
        return res


        