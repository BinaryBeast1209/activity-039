with open('input.txt', 'r') as file, open('output.txt', 'w') as new_file:
    for line in file:
        if not line.startswith('Coding'):
            new_file.write(line)