def maximalRectangle(matrix):
    if not matrix:
        return 0 

    n_cols = len(matrix[0])
    heights = [0] * n_cols 
    max_area = 0 

    for row in matrix:
        for i in range(n_cols):
            if row[i] == "1":
                heights[i] += 1 
            else:
                heights[i] = 0

        area = largestRectangleArea(heights)
        max_area = max(max_area, area)

    return max_area


def largestRectangleArea(heights):
    stack = []
    max_area = 0

    for i, h in enumerate(heights):
        start = i
        while stack and stack[-1][1] > h:
            index, height = stack.pop()
            max_area = max(max_area, height * (i - index))
            start = index
        stack.append((start, h))

    for i, h in stack:
        max_area = max(max_area, h * (len(heights) - i))

    return max_area

matrix = [
    ["1","0","1","0","0"],
    ["1","0","1","1","1"],
    ["1","1","1","1","1"],
    ["1","0","0","1","0"]
]

result = maximalRectangle(matrix)
print("Maximal rectangle area:", result)
