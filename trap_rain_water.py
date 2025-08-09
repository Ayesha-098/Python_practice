def trap_rain_water(heights):
    total_water = 0
    n = len(heights)

    for i in range(n):
        left_max = max(heights[:i+1])
        right_max = max(heights[i:])
        water_level = min(left_max, right_max)
        total_water += water_level - heights[i]

    return total_water


height = [0,1,0,2,1,0,1,3,2,1,2,1]
print(trap_rain_water(height))
