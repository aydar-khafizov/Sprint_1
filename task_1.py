time_string = '1h 45m,360s,25m,30m 120s,2h 60s'
time_parts = time_string.split(',')

total_min = 0

for part in time_parts:
    units = part.split()
    min_in_part = 0

    for unit in units:
        if 'h' in unit:
            hours = int(unit.replace('h',''))
            min_in_part += hours * 60
        elif 'm' in unit:
            min = int(unit.replace('m', ''))
            min_in_part += min
        elif 's' in unit:
            seconds = int(unit.replace('s',''))
            min_in_part += seconds / 60

    total_min += min_in_part
print(f'Всего минут: {total_min}')