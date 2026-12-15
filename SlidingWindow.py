
def max_average(marks, k):
    window_sum = sum(marks[:k])
    max_sum = window_sum

    for i in range(k, len(marks)):
        window_sum = window_sum - marks[i - k] + marks[i]

        if window_sum > max_sum:
            max_sum = window_sum

    return max_sum / k


marks = [60, 70, 80, 90, 50, 100, 85]
k = 3

print("Maximum Average:", max_average(marks, k))
