
def calculate_distance(input_str):
  curr_wp = 'r'
  travel_distance = 0

  for waypoint in input_str:
    next_wp = waypoint

    # Same waypoint, always increases by 6
    if curr_wp == next_wp:
      travel_distance += 6

    # Modulo provides wraparound calculation
    else:
      distance = waypoint_values[next_wp] - waypoint_values[curr_wp]
      travel_distance += distance % 6

    curr_wp = next_wp

  return travel_distance


# Open file, read program
with open("input", "r") as file:
  program = file.readline().strip()

# Establish waypoint dictionary
waypoint_values = {
  'r': 0, 
  'o': 1,
  'y': 2,
  'g': 3,
  'b': 4,
  'v': 5
}

print(calculate_distance(program))

# Build frequency table
waypoint_freqs = {}

for waypoint in program:
  if waypoint in waypoint_freqs:
    waypoint_freqs[waypoint] = waypoint_freqs[waypoint] + 1
  else:
    waypoint_freqs[waypoint] = 1

# Maximize distance
present_wps = set(waypoint_freqs.keys())
curr_wp = 'r'

total_distance = 0

while present_wps:
    best_wp = None
    max_distance = -1

    for wp in present_wps:
        distance = (waypoint_values[wp] - waypoint_values[curr_wp]) % 6 or 6
        if distance > max_distance:
            max_distance = distance
            best_wp = wp

    total_distance += max_distance
    curr_wp = best_wp
    present_wps.remove(best_wp)

for freqs in waypoint_freqs.values():
  total_distance += ((freqs - 1) * 6)

print(total_distance)
