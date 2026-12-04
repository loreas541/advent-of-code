import textwrap
def find_uniq_colors(line):
    return len(set(line)) - 1

def add_qmark(line, num):
    while len(line) % num != 0:
        line += "?"
    return line

def is_instruct_number(line, parts):
    new_line = add_qmark(line, parts)
    split_str = textwrap.wrap(new_line, parts)
    for i in range(parts):
        colors = set()
        for element in split_str:
            if element[i] != "?":
                colors.add(element[i])
            if len(colors) > 1:
                return False                  
                    
    return True

def find_instruct_number(line, count):
    new_count = max(count, 1)
    while True:
        if is_instruct_number(line, new_count):
            break
        else:
            new_count += 1
    return new_count

with open("day4_input.txt") as f:
    lines = f.read().splitlines()

instructions = 0
for line in lines:
    if not line.strip():
        continue
    ucolors = find_uniq_colors(line)
    tmp = find_instruct_number(line, ucolors)
    instructions += tmp

print(instructions)

