numbers = [1,2,3,4,5,6,7]

#finding mean of the array (we can also take user input)


mean = sum(numbers) / len(numbers)
print(mean)

#median tme
l = len(numbers)

if l % 2 == 0:
    median = (numbers[l // 2 - 1] + numbers[l//2] / 2)

else:
    median = numbers[l//2]

print("the mean is", mean)
print("the median is", median)
    