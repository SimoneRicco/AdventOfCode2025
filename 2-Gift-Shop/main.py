line = open("input.txt").read().strip()
ranges = line.split(",")

invalid_ids = 0

for element in ranges:
    first_id, last_id = element.split("-")
    # se inizia con 0 non è un id
    if first_id[0] == "0" or last_id[0] == "0":
        continue
    for i in range(int(first_id), int(last_id) + 1):
        # metto i a stringa per comodità
        i = str(i)
        if len(i) % 2 != 0:
            continue
        half = len(i) // 2
        # divido il numero a metà e controllo se le due metà sono uguali
        if i[:half] == i[half:]:
            invalid_ids += int(i)


print(f"Somma di id non validi (Parte 1): {invalid_ids}")


invalid_ids = 0

for element in ranges:
    first_id, last_id = element.split("-")
    # se inizia con 0 non è un id
    if first_id[0] == "0" or last_id[0] == "0":
        continue
    # ciclo numeri nel range
    for num in range(int(first_id), int(last_id) + 1):
        num = str(num)
        length = len(num)
        for i in range(1, length):
            # il blocco deve dividere perfettamente la lunghezza
            if length % i != 0:
                continue
            block = num[:i]
            if (length // i) >= 2 and block * (length // i) == num:
                invalid_ids += int(num)
                break

print(f"Somma di id non validi (Parte 2): {invalid_ids}")
