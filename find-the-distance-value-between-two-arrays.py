class Solution:
    def findTheDistanceValue(self, arr1: list[int], arr2: list[int], d: int) -> int:
        arr2.sort()
        count = 0
        for x in arr1:
            l, r = 0, len(arr2) - 1
            valid = True
            while l <= r:
                mid = (l + r) // 2
                if abs(x - arr2[mid]) <= d:
                    valid = False
                    break
                elif arr2[mid] < x:
                    l = mid + 1
                else:
                    r = mid - 1
            if valid:
                count += 1
        return count
