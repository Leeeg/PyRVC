import importlib, pkgutil, json

modules = ["gradio_client", "httpx", "httpcore", "websockets", "websocket", "websocket_client"]
print("=== import tests ===")
for m in modules:
    try:
        mod = importlib.import_module(m)
        ver = getattr(mod, "__version__", getattr(mod, "version", "unknown"))
        print(f"{m}: imported, version={ver}")
    except Exception as e:
        print(f"{m}: import failed: {type(e).__name__}: {e}")

print("\n=== pip list (top packages) ===")
try:
    import pkg_resources
    pkgs = sorted([(d.project_name, d.version) for d in pkg_resources.working_set])
    for name, ver in pkgs:
        if name.lower() in ("gradio-client","httpx","httpcore","websockets","websocket-client","gradio"):
            print(name, ver)
except Exception as e:
    print('pkg_resources error:', e)
