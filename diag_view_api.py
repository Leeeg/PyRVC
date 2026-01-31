import json
from gradio_client import Client

c = Client("http://127.0.0.1:7897")
api = c.view_api()
named = api.get("named_endpoints", {})
key = "/infer_refresh"
print("=== /infer_refresh metadata ===")
print(json.dumps(named.get(key), indent=2, ensure_ascii=False))
print('\n=== top-level keys of view_api ===')
print(list(api.keys()))
