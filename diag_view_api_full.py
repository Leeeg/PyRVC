import json
from gradio_client import Client

c = Client("http://127.0.0.1:7897")
api = c.view_api(all_endpoints=True)
print(json.dumps(api, indent=2, ensure_ascii=False)[:2000])
