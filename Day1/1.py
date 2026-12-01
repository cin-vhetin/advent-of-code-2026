# Day 1- Find the 3 numbers with the highest countsm and multiply those numbers together
# Java would have been a better choice for this one

# now I remember why I love Python
from collections import Counter

part_1_input = '/home/david/code/AoC26/Day1/1_input.txt'

id_count = Counter()

with open(part_1_input, 'r') as file:
    for crate_id in file:
        id_count[crate_id.rstrip()] += 1

top_three_ids = id_count.most_common(3)

most_common_ids_multiplied = 1
print('Top three:')
for top_id in top_three_ids:
    # yes I know I can just print the tuples.....
    print(str(top_id[0]) + ': ' + str(top_id[1]))
    most_common_ids_multiplied *= int(top_id[0])

print('ID counts multiplied for most common: ' + str(most_common_ids_multiplied))

# using python for this is basically cheating
least_common_ids = id_count.most_common()[:-4:-1]
least_common_multiplied = 1

for lowest_id in least_common_ids:
    least_common_multiplied *= int(lowest_id[0])

print('ID counts multipled for least common: ' + str(least_common_multiplied))
