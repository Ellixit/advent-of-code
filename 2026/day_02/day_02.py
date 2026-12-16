
def calculate_distance(input_str):
  curr_wp = waypoints['r']
  travel_distance = 0

  for waypoint in input_str:
    next_wp = waypoints[waypoint]

    # Same waypoint, always increases by 6
    if curr_wp == next_wp:
      travel_distance += 6

    # Modulo provides wraparound calculation
    else:
      distance = next_wp - curr_wp
      travel_distance += distance % 6

    curr_wp = next_wp

  return travel_distance


# Open file, read program
with open("input", "r") as file:
  program = file.readline().strip()

# Establish waypoint dictionary
waypoints = {
  'r': 0, 
  'o': 1,
  'y': 2,
  'g': 3,
  'b': 4,
  'v': 5
}

print(calculate_distance(program))
