time_string = '1h 45m,360s,25m,30m 120s,2h 60s'

parts = time_string.split(',')

total_minutes = 0

for part in parts:
    units = part.split()
    
    for unit in units:
        if 'h' in unit:
            hours = int(unit.replace('h', ''))
            total_minutes += hours * 60
        elif 'm' in unit:
            minutes = int(unit.replace('m', ''))
            total_minutes += minutes
        elif 's' in unit:
            seconds = int(unit.replace('s', ''))
            total_minutes += seconds // 60

print(total_minutes)