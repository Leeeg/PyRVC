from gradio_client import Client
client = Client("http://127.0.0.1:7897")
print(client.view_api())
