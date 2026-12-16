
id_dict = {}

# Open input, read line-by-line
with open("input", "r") as file:

  for line in file:

    line = line.strip()

    if line in id_dict:
      id_dict[line] = id_dict[line] + 1
    else:
      id_dict[line] = 1

ids = id_dict.items()

# Sort ids by frequency, ascending
sorted_ids = sorted(ids, key=lambda x: x[1])
first  = sorted_ids[0][0].strip()
second = sorted_ids[1][0].strip()
third  = sorted_ids[2][0].strip()

print(f"\nThe three least common IDs are:\n1. [{first}]\n2. [{second}]\n3. [{third}]")

final = int(first) * int(second) * int(third)

print(f"The value is {final}")

# Sort ids by frequency, descending
sorted_ids = sorted(ids, key=lambda x: x[1], reverse=True)
first  = sorted_ids[0][0].strip()
second = sorted_ids[1][0].strip()
third  = sorted_ids[2][0].strip()

print(f"\nThe three most common IDs are:\n1. [{first}]\n2. [{second}]\n3. [{third}]")

final = int(first) * int(second) * int(third)

print(f"The value is {final}")
