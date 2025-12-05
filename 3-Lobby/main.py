result = 0
with open("input.txt", "r") as file:
    for line in file:
        line = line.strip()   # rimuove il carattere \n finale
        maxval = 0
        for i in range(len(str(line))):
            for j in range(len(str(line))):
                if int(line[i] + line[j]) > maxval:
                    max = line[i] + line[j]



print(f"(Parte 1) il risultato è: {result}")

