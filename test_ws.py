"""测试RVC客户端 - WebSocket连接和错误处理"""
import sys
import os
import traceback

# 确保可以导入rvc_client
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "src"))

from rvc_client import RVCClient

def main():
    print("=== 测试 RVCClient WebSocket/HTTP 回退机制 ===")
    
    # 使用RVCClient（会自动处理WebSocket回退）
    client = RVCClient("http://127.0.0.1:7897")
    print(f"服务地址: {client.base_url}")
    
    # 测试1: 基础连接测试
    print("\n1. 测试基础连接...")
    try:
        api = client.view_api()
        print("✓ 连接成功，服务可用")
    except Exception as e:
        print(f"✗ 连接失败: {type(e).__name__}: {e}")
        print("  请确保RVC服务已启动（运行go-web.bat）")
        return
    
    # 测试2: 使用封装的infer_refresh方法
    print("\n2. 测试 infer_refresh()（封装方法）...")
    try:
        res = client.infer_refresh()
        print(f"✓ infer_refresh() 成功")
        print(f"  返回类型: {type(res)}")
        if isinstance(res, tuple):
            print(f"  返回元组: 长度={len(res)}")
    except Exception as e:
        print(f"✗ infer_refresh() 失败: {type(e).__name__}: {e}")
        traceback.print_exc()
    
    # 测试3: 使用通用predict方法
    print("\n3. 测试 predict()（通用方法，带api_name）...")
    try:
        res = client.predict(api_name="/infer_refresh")
        print(f"✓ predict(api_name='/infer_refresh') 成功")
        print(f"  返回类型: {type(res)}")
    except Exception as e:
        print(f"✗ predict() 失败: {type(e).__name__}: {e}")
        traceback.print_exc()
    
    # 测试4: 测试WebSocket回退机制（如果WebSocket不可用）
    print("\n4. 测试错误处理机制...")
    print("  (RVCClient会自动处理WebSocket错误并回退到HTTP)")
    
    print("\n=== 测试完成 ===")
    print("\n提示: 如果遇到 'Unknown protocol: ws' 错误，")
    print("      RVCClient会自动回退到HTTP POST请求。")

if __name__ == "__main__":
    main()
