with open("input",'r') as f:
    input = f.read().splitlines()

def most_occurring(input, reverse=True):
    counter = {}
    for n in input:
        counter[n] = counter.get(n,0) + 1

    sort = sorted(counter, key=lambda k: counter[k], reverse=reverse)[0:3]
    res = 1
    for nums in sort:
        res = res*int(nums)
    return res
print(most_occurring(input))
print(most_occurring(input, reverse=False))
