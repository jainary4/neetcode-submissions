from collections import defaultdict
class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        '''we can solve this by having 3 dicts each will contain a set as its values. we will have a dict for rows , one for columns and one for the boxes. the key for the boxes will be (r//3, c//3) where r is the row index and c is the column index. '''
        rows= defaultdict(set)
        columns= defaultdict(set)
        boxes= defaultdict(set)
        for r in range(9):
            for c in range(9):
                value= board[r][c]
                if value==".":
                    continue  # when value is empty we ignore the entry
                box_r= r//3
                box_c= c//3
                if value in rows[r] or value in columns[c] or value in boxes[(box_r,box_c)]:
                    return False
                rows[r].add(value)
                columns[c].add(value)
                boxes[(box_r,box_c)].add(value)
        
        return True



        