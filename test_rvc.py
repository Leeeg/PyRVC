"""测试RVC客户端 - 使用封装的RVCClient"""
import sys
import os

# 确保可以导入rvc_client
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "src"))

from rvc_client import RVCClient

def main():
    # 使用RVCClient而不是直接使用gradio_client
    client = RVCClient("http://127.0.0.1:7897")
    
    print("=== 测试 RVCClient ===")
    print(f"服务地址: {client.base_url}")
    
    # 测试1: 查看API
    print("\n1. 测试 view_api()...")
    try:
        api = client.view_api()
        print("✓ view_api() 成功")
        if api and isinstance(api, dict) and "named_endpoints" in api:
            named_endpoints = api.get("named_endpoints")
            if named_endpoints:
                endpoints = list(named_endpoints.keys())
                print(f"  可用端点数量: {len(endpoints)}")
                print(f"  示例端点: {endpoints[:3]}")
            else:
                print("  警告: named_endpoints 为空")
        else:
            print(f"  警告: API 返回格式异常: {type(api)}")
    except Exception as e:
        print(f"✗ view_api() 失败: {e}")
        import traceback
        traceback.print_exc()
        return
    
    # 测试2: infer_refresh_batch（无需参数）
    print("\n2. 测试 infer_refresh_batch()...")
    try:
        dropdown = client.infer_refresh_batch()
        print(f"✓ infer_refresh_batch() 成功")
        print(f"  返回类型: {type(dropdown)}")
        if isinstance(dropdown, (list, tuple)):
            print(f"  返回项数: {len(dropdown)}")
    except Exception as e:
        print(f"✗ infer_refresh_batch() 失败: {e}")
    
    # 测试3: infer_refresh
    print("\n3. 测试 infer_refresh()...")
    try:
        result = client.infer_refresh()
        print(f"✓ infer_refresh() 成功")
        print(f"  返回类型: {type(result)}")
        if isinstance(result, tuple):
            print(f"  返回元组长度: {len(result)}")
    except Exception as e:
        print(f"✗ infer_refresh() 失败: {e}")
    
    print("\n=== 测试完成 ===")

if __name__ == "__main__":
    main()
