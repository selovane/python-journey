
nums = [int(x) for x in input('Enter numbers: ').split()]
cnt = len(nums)
ttl = sum(nums)
if cnt == 0:
    print('List must have at least 1 item')
else:
    avr = f'{ttl / cnt:.2f}'

    print(cnt, ttl, avr)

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