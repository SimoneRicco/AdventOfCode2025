import fileinput

pos = 50          # la rotella parte da 50
count_zero = 0    # quante volte raggiunge 0

for line in fileinput.input("input.txt"):
    line = line.strip()
    direction = line[0]
    distance = int(line[1:])
    
    if direction == "L":
        pos = (pos - distance) % 100
    elif direction == "R":
        pos = (pos + distance) % 100

    if pos == 0:
        count_zero += 1

print(f"Second solution is {count_zero}")


pos = 50            # Parte da 50
count_zero = 0      # Conto tutti gli zeri
first_k = 0

for line in fileinput.input("input.txt"):
    line = line.strip()
    if not line:
        continue
    direction = line[0]
    number = int(line[1:])

    # calcola quante volte si passa per 0 durante questa rotazione
    if direction == "R":
        first_k = (-pos) % 100
    elif direction == "L":
        first_k = pos % 100

    # interpreta il caso 0 come 100 (primo k positivo)
    if first_k == 0:
        first_k = 100

    if first_k <= number:
        count_here = 1 + (number - first_k) // 100
    else:
        count_here = 0

    count_zero += count_here

    # aggiorna la posizione finale dopo la rotazione
    if direction == "R":
        pos = (pos + number) % 100
    else:
        pos = (pos - number) % 100

print(f"Second solution is {count_zero}")

