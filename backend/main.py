from fastapi import FastAPI, UploadFile, Form
from fastapi.middleware.cors import CORSMiddleware
from parser.arp_parser import parse_arp_table
from parser.mac_parser import parse_mac_table

app = FastAPI()

# Allow CORS for Streamlit frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # For production, restrict this
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/analyze/")
async def analyze(
    arp_file: UploadFile,
    mac_file: UploadFile,
    device_type: str = Form(...)
):
    arp_data = await arp_file.read()
    mac_data = await mac_file.read()
    arp_entries = parse_arp_table(arp_data.decode('utf-8', errors='ignore'), device_type)
    mac_entries = parse_mac_table(mac_data.decode('utf-8', errors='ignore'))

    mac_map = {entry['mac']: entry['port'] for entry in mac_entries}
    for entry in arp_entries:
        entry['port'] = mac_map.get(entry['mac'], 'Unknown')

    return {'entries': arp_entries}
