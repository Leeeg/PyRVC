import inspect
import gradio_client.client as gc

print('=== Client.submit source ===')
print(inspect.getsource(gc.Client.submit))
