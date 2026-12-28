class Solution:
    def sortPeople(self, names: List[str], heights: List[int]) -> List[str]:
        mp = {}
        for i in range(len(heights)):
            mp[heights[i]] = names[i]

        return [mp[height] for height in sorted(mp, reverse=True)]