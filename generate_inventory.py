import json
import os
from collections import defaultdict
from dotenv import load_dotenv

load_dotenv()

# Path to HA storage files (configured in .env)
STORAGE_DIR = os.getenv('HA_CONFIG_PATH', '/config/.storage')
AREA_REGISTRY = os.path.join(STORAGE_DIR, "core.area_registry")
DEVICE_REGISTRY = os.path.join(STORAGE_DIR, "core.device_registry")
ENTITY_REGISTRY = os.path.join(STORAGE_DIR, "core.entity_registry")

def load_json_file(path):
    try:
        with open(path, 'r') as f:
            return json.load(f)
    except Exception as e:
        print(f"Error loading {path}: {e}")
        return None

def main():
    areas_data = load_json_file(AREA_REGISTRY)
    devices_data = load_json_file(DEVICE_REGISTRY)
    entities_data = load_json_file(ENTITY_REGISTRY)

    if not (areas_data and devices_data and entities_data):
        print("Failed to load registries. Ensure HA_CONFIG_PATH is set correctly in .env")
        return

    # Map Areas: ID -> Name
    areas = {a['id']: a['name'] for a in areas_data['data']['areas']}
    areas['unknown'] = "Unassigned / System"

    # Map Devices: ID -> {name, area_id}
    devices = {}
    for d in devices_data['data']['devices']:
        devices[d['id']] = {
            'name': d.get('name_by_user') or d.get('name') or "Unknown Device",
            'area_id': d.get('area_id')
        }

    inventory = defaultdict(list)

    for e in entities_data['data']['entities']:
        entity_id = e['entity_id']
        device_id = e.get('device_id')
        area_id = e.get('area_id')
        device_name = "No Device"
        
        if device_id and device_id in devices:
            device = devices[device_id]
            device_name = device['name']
            if not area_id:
                area_id = device['area_id']
        
        area_name = areas.get(area_id, "Unassigned / System")
        name = e.get('name') or e.get('original_name') or entity_id
        
        inventory[area_name].append({
            'entity_id': entity_id,
            'name': name,
            'device': device_name
        })

    print("# Home Assistant Device Inventory")
    print(f"\n**Generated on:** {os.popen('date').read().strip()}")

    sorted_areas = sorted(inventory.keys(), key=lambda x: (x == "Unassigned / System", x))

    for area in sorted_areas:
        print(f"\n## {area}")
        print("| Entity ID | Name | Device |")
        print("| :--- | :--- | :--- |")
        items = sorted(inventory[area], key=lambda x: x['entity_id'])
        for item in items:
            print(f"| `{item['entity_id']}` | {item['name']} | {item['device']} |")

if __name__ == "__main__":
    main()
