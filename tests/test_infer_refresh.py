"""独立测试 infer_refresh 接口

运行方式（项目根目录）：
    python -m tests.test_infer_refresh
或：
    python tests/test_infer_refresh.py
"""
import sys
import os

# 将项目根目录加入 PYTHONPATH，以便导入 rvc_client
_project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(_project_root, "src"))

from rvc_client import RVCClient


def main():
    base_url = os.getenv("RVC_URL", "http://127.0.0.1:7897")
    print(f"=== 测试 infer_refresh 接口 ===")
    print(f"服务地址: {base_url}\n")

    client = RVCClient(base_url)

    try:
        print("调用 client.infer_refresh() ...")
        result = client.infer_refresh()
        print("✓ infer_refresh() 调用成功")
        print(f"  返回类型: {type(result)}")
        if isinstance(result, (list, tuple)):
            print(f"  返回长度: {len(result)}")
            for i, item in enumerate(result):
                if isinstance(item, (list, tuple)):
                    print(f"  [{i}] 类型={type(item)}, 长度={len(item)}")
                else:
                    print(f"  [{i}] 类型={type(item)}, 值={item}")
        else:
            print(f"  返回值: {result}")
    except Exception as e:
        print(f"✗ infer_refresh() 调用失败: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

    print("\n=== 测试完成 ===")


if __name__ == "__main__":
    main()
