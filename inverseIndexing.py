count = 0
matches = 0

with open('data/bnc.csv', 'r', encoding='utf-8') as file:
    for line in file:
        if len(line.split('|')) > 3:
            count += 1
            if line.split('|')[4].lower() == 'the':
                matches += 1

print(f"Total lines processed: {count}")
print(f"Total matches found: {matches}")
