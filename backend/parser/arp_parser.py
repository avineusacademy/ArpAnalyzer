import re

def parse_arp_table(file_content, device_type):
    entries = []
    lines = file_content.splitlines()

    if device_type.lower() == 'cisco':
        regex = r'Internet\s+(\d+\.\d+\.\d+\.\d+)\s+\d+\s+([0-9a-f.]+)\s+ARPA'
    elif device_type.lower() == 'juniper':
        regex = r'(\d+\.\d+\.\d+\.\d+)\s+[a-z]+\s+([0-9a-f:]+)'
    elif device_type.lower() == 'linux':
        regex = r'(\d+\.\d+\.\d+\.\d+)\s+\w+\s+([0-9a-f:]+)'
    else:
        return []

    for line in lines:
        match = re.search(regex, line, re.IGNORECASE)
        if match:
            mac_raw = match.group(2).lower()
            mac = mac_raw.replace('.', '').replace(':', '')  # Normalize MAC to no separator
            entries.append({'ip': match.group(1), 'mac': mac})
    return entries
