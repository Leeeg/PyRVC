# rvc-service Python client demo

这是一个最小的 Python 项目示例，用于调用本地运行的 RVC HTTP 服务（示例地址 `http://localhost:50021`）。

包含文件

- `src/rvc_client/client.py`：一个小型客户端类 `RVCClient`。
- `run_demo.py`：示例运行脚本，会把 `src` 加入 `PYTHONPATH` 并调用客户端。
- `requirements.txt`：需要的依赖。
- `.env.example`：环境变量示例。

安装与运行

1. 建议在虚拟环境中安装依赖：

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

2. 复制并编辑 `.env.example` 为 `.env`（可选）：

```powershell
copy .env.example .env
# 编辑 .env 如果你的 RVC 服务在不同地址
```

3. 运行示例：

```powershell
python run_demo.py
```

用法说明

- `RVCClient(base_url)`：设置服务的基础 URL。
- `health()`：检查 `{base_url}/health` 是否返回 200。
- `infer(endpoint, payload)`：向 `{base_url}/{endpoint}` 发送 JSON POST 请求并返回 JSON 响应。

根据你本地的 RVC 服务接口，调整 `endpoint` 和 `payload`。
