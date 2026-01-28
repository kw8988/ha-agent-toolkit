import os
import requests
import json
import argparse
from datetime import datetime, timedelta
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class HAManager:
    def __init__(self):
        self.api_key = os.getenv('HA_TOKEN')
        self.base_url = os.getenv('HA_URL', 'http://homeassistant:8123').rstrip('/')
        self.headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }

    def _get(self, endpoint, params=None):
        response = requests.get(f"{self.base_url}/api/{endpoint}", headers=self.headers, params=params)
        response.raise_for_status()
        return response.json()

    def _post(self, endpoint, data=None):
        response = requests.post(f"{self.base_url}/api/{endpoint}", headers=self.headers, json=data)
        response.raise_for_status()
        return response.json()

    def get_states(self, entity_id=None):
        endpoint = f"states/{entity_id}" if entity_id else "states"
        return self._get(endpoint)

    def call_service(self, domain, service, data=None):
        return self._post(f"services/{domain}/{service}", data)

    def get_logbook(self, start_time=None):
        if not start_time:
            # Default to last 1 hour
            start_time = (datetime.utcnow() - timedelta(hours=1)).isoformat() + "Z"
        return self._get(f"logbook/{start_time}")

    def get_history(self, entity_ids, start_time=None):
        if not start_time:
            start_time = (datetime.utcnow() - timedelta(hours=1)).isoformat() + "Z"
        params = {"filter_entity_id": entity_ids} if entity_ids else {}
        return self._get(f"history/period/{start_time}", params=params)

    def check_config(self):
        return self._post("config/core/check_config")

def main():
    parser = argparse.ArgumentParser(description="Home Assistant Manager CLI for AI Agents")
    parser.add_argument("--get-states", action="store_true", help="Get all entity states")
    parser.add_argument("--entity", type=str, help="Specific entity_id for states or history")
    parser.add_argument("--call-service", nargs=2, metavar=('DOMAIN', 'SERVICE'), help="Call a service")
    parser.add_argument("--service-data", type=str, help="JSON data for service call")
    parser.add_argument("--logbook", type=str, help="Get logbook entries (ISO timestamp)")
    parser.add_argument("--history", type=str, help="ISO start time for history")
    parser.add_argument("--check-config", action="store_true", help="Perform a configuration check")
    parser.add_argument("--test", action="store_true", help="Test connectivity")

    args = parser.parse_args()
    ha = HAManager()

    try:
        if args.test:
            res = ha._get("config")
            print(f"✅ Connected to Home Assistant: {res.get('location_name', 'Unknown')}")
        elif args.get_states:
            print(json.dumps(ha.get_states(args.entity), indent=2))
        elif args.call_service:
            data = json.loads(args.service_data) if args.service_data else None
            print(json.dumps(ha.call_service(args.call_service[0], args.call_service[1], data), indent=2))
        elif args.logbook:
            print(json.dumps(ha.get_logbook(args.logbook), indent=2))
        elif args.history:
            print(json.dumps(ha.get_history(args.entity, args.history), indent=2))
        elif args.check_config:
            print(json.dumps(ha.check_config(), indent=2))
        else:
            parser.print_help()
    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    main()
