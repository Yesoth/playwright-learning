lst = [10, 50, 90, 120, 30]

# Standard Bubble Sort algorithm to sort the array in ascending order
for i in range(len(lst)):
    for j in range(i + 1, len(lst)):
        if lst[i] > lst[j]:
            # Swap elements
            lst[i], lst[j] = lst[j], lst[i]

print(lst[-1])

#--------------------

s = "automation"

dct = {}

dup = []

for c in s:
  dct[c] = dct.get(c, 0) + 1

# Find duplicate keys and format them as 'char : count'
for ch, count in dct.items():
  if count > 1:
    dup.append(f'{ch} : {count}')

# Print each duplicate on a new line
for item in dup:
  print(item)