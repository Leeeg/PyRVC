"""示例运行脚本：演示如何使用 `src/rvc_client/client.py` 中的方法调用本地 RVC 服务。

运行：`python run_demo.py`。
"""
import os
import sys
from dotenv import load_dotenv

# 确保 src 可导入
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "src"))

from rvc_client import RVCClient

load_dotenv()

base = os.getenv("RVC_URL", "http://127.0.0.1:7897")
client = RVCClient(base)

print("RVC base URL:", base)

# 打印服务 API（获取 Gradio 接口视图）
print("\n--- Testing view_api() ---")
try:
    api = client.view_api()
    print("✓ Connected to Gradio service")
    # 从视图中统计端点或显示简要信息
    if api and isinstance(api, dict) and "named_endpoints" in api:
        named_endpoints = api.get("named_endpoints")
        if named_endpoints:
            endpoint_list = list(named_endpoints.keys())
            print(f"✓ Available endpoints: {len(endpoint_list)} total")
            print(f"  示例端点: {endpoint_list[:5]}...")  # 显示前 5 个
        else:
            print(f"✓ API view returned (named_endpoints为空)")
    else:
        print(f"✓ API view returned (格式: {type(api)})")
except Exception as e:
    print(f"✗ view_api failed: {e}")
    import traceback
    traceback.print_exc()
    print("  提示: 请确保RVC服务已启动（运行go-web.bat）")
    sys.exit(1)

# 演示：调用 /infer_refresh 刷新（无需音频）
print("\n--- Testing infer_refresh() ---")
try:
    result = client.infer_refresh()
    print(f"✓ infer_refresh() returned: {type(result)}")
except Exception as e:
    print(f"✗ infer_refresh() failed: {e}")

# 演示：调用 /infer_convert（如果有本地音频文件）
print("\n--- Testing infer_convert() ---")
demo_audio = os.path.join(os.path.dirname(__file__), "example.wav")
if os.path.exists(demo_audio):
    try:
        output_info, output_audio = client.infer_convert(
            speaker_id=0,
            input_audio_path=demo_audio,
            transpose_semitones=0.0,
            f0_algorithm="rmvpe",
        )
        print(f"✓ infer_convert succeeded")
        print(f"  Output info: {output_info[:100] if isinstance(output_info, str) else output_info}")
    except Exception as e:
        print(f"✗ infer_convert failed: {e}")
else:
    print(f"ℹ No example.wav found. To test infer_convert, provide an audio file at {demo_audio}")

print("\n--- Done ---")
