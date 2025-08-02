import re

def parse_mac_table(file_content):
    entries = []
    lines = file_content.splitlines()

    # This regex expects MAC format like 0050.56bf.2b90 or 00:50:56:bf:2b:90
    regex = r'([0-9a-f:.]+)\s+\S+\s+(\S+)'

    for line in lines:
        match = re.search(regex, line.lower())
        if match:
            mac_raw = match.group(1)
            mac = mac_raw.replace('.', '').replace(':', '')  # Normalize MAC to no separator
            entries.append({'mac': mac, 'port': match.group(2)})
    return entries
