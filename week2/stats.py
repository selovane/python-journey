nums = input().split()
for i in range(len(nums)):
    nums[i] = int(nums[i])

count = len(nums)
total = sum(nums)
if count == 0:
    print('List must have at least 1 item')
else:
    average = total / count

    print(f'Length of the list: {count}\nTotal: {total} \nAverage:{average:.2f}')

    mx = nums[0]
    mn = nums[0]
    for n in nums:
        if n > mx:
            mx = n

        if n < mn:
            mn = n

    print(max(nums), mx)
    print(min(nums), mn)
    print(sorted(nums), nums)

    # with an empty list division by zero happens when calculating average