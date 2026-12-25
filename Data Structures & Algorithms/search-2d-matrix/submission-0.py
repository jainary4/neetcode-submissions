class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        '''we can access this matrix as a continuous array and use binary search on it because last element of a previous row is always smaller than the fist element of the next array.  we will have a continuous array index for the matix where row= i//column and column= i % column and i will go from 0 to n*m where n= len(matrix) and m= len(matrix[0])
        and we will find mid and do normal binary search and will map the index i to the row and column to find the element in the matrix and test if its equal to target'''
        row= len(matrix)
        column= len(matrix[0])
        left= 0
        right= row*column-1
        while left<= right:
            mid= (left+right)//2
            mid_row= mid//column
            mid_column= mid%column
            if matrix[mid_row][mid_column]==target:
                return True
            elif matrix[mid_row][mid_column] > target:
                # this means the target is on the left side of the nested list so we will set right = mid-1
                right= mid-1
            else:
                left= mid+1
        
        return False

        