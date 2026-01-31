"""RVC 服务客户端封装（使用 Gradio Client）

这个模块为本地运行的 RVC Gradio 应用提供便捷的 Python 客户端封装。
它使用官方的 `gradio_client.Client` 与服务通信，确保与 Gradio 的实际 API 格式兼容。

每个方法对应 `client.view_api()` 中的一个命名端点（api_name）。
"""

from typing import Any, Dict, Optional
import requests
from gradio_client import Client


class RVCClient:
    """用于调用本地 RVC Gradio 服务的客户端。

    参数:
    - `base_url`: 服务基地址，如 http://127.0.0.1:7897
    """

    def __init__(self, base_url: str = "http://127.0.0.1:7897") -> None:
        self.base_url = base_url.rstrip("/")
        self._client = Client(self.base_url)

    def view_api(self, all_endpoints: bool = False, print_info: bool = True, return_format: str = "dict") -> Dict[str, Any]:
        """返回服务的 API 视图（命名端点及其参数签名）。
        
        参数:
        - `all_endpoints`: 是否包含未命名的端点（默认 False）
        - `print_info`: 是否打印 API 信息（默认 True）
        - `return_format`: 返回格式，'dict' 返回字典，'str' 返回字符串（默认 'dict'）
        
        返回值结构与 Gradio 的 `Client.view_api()` 一致，包含所有可调用的端点。
        """
        result = self._client.view_api(
            all_endpoints=all_endpoints,
            print_info=print_info,
            return_format=return_format
        )
        # 如果返回 None，尝试获取内部 API 信息
        if result is None:
            # 尝试从内部获取 API 信息
            try:
                if hasattr(self._client, 'api_info'):
                    api_info = self._client.api_info
                    if api_info is not None:
                        return api_info
                elif hasattr(self._client, '_api_info'):
                    api_info = self._client._api_info
                    if api_info is not None:
                        return api_info
            except Exception:
                pass
            # 如果仍然无法获取，返回一个基本结构
            return {
                "named_endpoints": {},
                "unnamed_endpoints": []
            }
        return result

    # ------------------------------------------------------------------
    # 常用推理接口
    # ------------------------------------------------------------------

    def infer_clean(self) -> Any:
        """调用 `/infer_clean` — 推理音色（无参数）。"""
        return self.predict(api_name="/infer_clean")

    def infer_refresh(self) -> tuple:
        """调用 `/infer_refresh` — 刷新推理音色下拉及 index 下拉。
        
        返回值：(推理音色, index 下拉)
        """
        return self.predict(api_name="/infer_refresh")

    def infer_convert(self,
                      speaker_id: int,
                      input_audio_path: str,
                      transpose_semitones: float = 0.0,
                      f0_file: Optional[Dict[str, Any]] = None,
                      f0_algorithm: str = "rmvpe",
                      feature_db_path: str = "",
                      index_dropdown: Optional[Any] = None,
                      feature_ratio: float = 0.5,
                      median_filter_radius: int = 0,
                      resample_rate: int = 0,
                      source_env_replace_ratio: float = 0.0,
                      consonant_protection: float = 0.5,
                      ) -> tuple:
        """调用 `/infer_convert` — 单文件语音转换（主要推理接口）。

        参数说明：
        - `speaker_id`: 目标说话人 id（整数下标）
        - `input_audio_path`: 源音频文件路径
        - `transpose_semitones`: 变调整数（半音），正值升调，负值降调
        - `f0_file`: 可选的 f0 曲线文件（Gradio 文件上传后的字典）
        - `f0_algorithm`: 音高提取算法（'harvest', 'crepe', 'rmvpe' 等）
        - `feature_db_path`: 特征检索库路径（为空则使用下拉选择）
        - `index_dropdown`: 从 index 下拉中选择的索引文件
        - `feature_ratio`: 检索特征占比（0-1）
        - `median_filter_radius`: 中值滤波半径（削弱哑音）
        - `resample_rate`: 最终采样率（0 为不重采样）
        - `source_env_replace_ratio`: 源/输出音量包络融合比（0-1，靠近 1 使用输出包络）
        - `consonant_protection`: 清辅音和呼吸声保护（0-1，0.5 为默认）

        返回值：(输出信息字符串, 输出音频)
        """
        return self.predict(
            speaker_id,
            input_audio_path,
            transpose_semitones,
            f0_file,
            f0_algorithm,
            feature_db_path,
            index_dropdown,
            feature_ratio,
            median_filter_radius,
            resample_rate,
            source_env_replace_ratio,
            consonant_protection,
            api_name="/infer_convert"
        )

    def infer_refresh_batch(self) -> Any:
        """调用 `/infer_refresh_batch` — 刷新批量处理的 index 下拉。
        
        返回值：index 下拉的选项
        """
        return self.predict(api_name="/infer_refresh_batch")

    def infer_convert_batch(self,
                            speaker_id: int,
                            input_audio_folder: str,
                            output_folder: str,
                            input_audio_files: Optional[Any] = None,
                            transpose_semitones: float = 0.0,
                            f0_algorithm: str = "rmvpe",
                            feature_db_path: str = "",
                            index_dropdown: Optional[Any] = None,
                            feature_ratio: float = 0.5,
                            median_filter_radius: int = 0,
                            resample_rate: int = 0,
                            source_env_replace_ratio: float = 0.0,
                            consonant_protection: float = 0.5,
                            export_format: str = "wav") -> str:
        """调用 `/infer_convert_batch` — 批量转换音频文件。

        参数说明：
        - `speaker_id`: 目标说话人 id
        - `input_audio_folder`: 输入音频文件夹路径
        - `output_folder`: 输出文件夹路径
        - `input_audio_files`: 批量输入的音频文件（或 None 优先使用文件夹）
        - `transpose_semitones`: 变调整数
        - `f0_algorithm`: 音高提取算法
        - `feature_db_path`: 特征检索库路径
        - `index_dropdown`: index 下拉选择
        - `feature_ratio`: 检索特征占比
        - `median_filter_radius`: 中值滤波半径
        - `resample_rate`: 重采样率
        - `source_env_replace_ratio`: 音量包络融合比
        - `consonant_protection`: 清辅音保护
        - `export_format`: 导出文件格式（如 'wav'）

        返回值：输出信息字符串
        """
        return self.predict(
            speaker_id,
            input_audio_folder,
            output_folder,
            input_audio_files,
            transpose_semitones,
            f0_algorithm,
            feature_db_path,
            index_dropdown,
            feature_ratio,
            median_filter_radius,
            resample_rate,
            source_env_replace_ratio,
            consonant_protection,
            export_format,
            api_name="/infer_convert_batch"
        )

    def infer_change_voice(self,
                           voice_dropdown: Any,
                           consonant_protect_1: float,
                           consonant_protect_2: float) -> tuple:
        """调用 `/infer_change_voice` — 变更当前音色或参数。

        返回值为多个输出字段的元组。
        """
        return self.predict(
            voice_dropdown,
            consonant_protect_1,
            consonant_protect_2,
            api_name="/infer_change_voice"
        )

    def uvr_convert(self,
                    model: Any,
                    input_audio_folder: str,
                    output_main_vocal: str,
                    input_audio_files: Optional[Any] = None,
                    output_background: str = "",
                    vocal_extraction_aggressiveness: float = 0.5,
                    export_format: str = "wav") -> str:
        """调用 `/uvr_convert` — UVR 音源分离与转换。

        参数说明：
        - `model`: UVR 模型选择
        - `input_audio_folder`: 输入音频文件夹
        - `output_main_vocal`: 输出主人声文件夹
        - `input_audio_files`: 批量输入的文件（或 None）
        - `output_background`: 输出背景/伴奏文件夹
        - `vocal_extraction_aggressiveness`: 人声提取激进程度（0-1）
        - `export_format`: 导出格式

        返回值：输出信息
        """
        return self.predict(
            model,
            input_audio_folder,
            output_main_vocal,
            input_audio_files,
            output_background,
            vocal_extraction_aggressiveness,
            export_format,
            api_name="/uvr_convert"
        )

    # ------------------------------------------------------------------
    # 模型训练相关接口
    # ------------------------------------------------------------------

    def train_preprocess(self,
                         input_folder: str,
                         experiment_name: str,
                         target_sample_rate: str,
                         cpu_processes: int) -> str:
        """调用 `/train_preprocess` — 训练前处理与数据准备。"""
        return self.predict(
            input_folder,
            experiment_name,
            target_sample_rate,
            cpu_processes,
            api_name="/train_preprocess"
        )

    def train_extract_f0_feature(self,
                                 gpu_indices: str,
                                 cpu_processes: int,
                                 f0_algorithm: str,
                                 f0_guidance: str,
                                 experiment_name: str,
                                 version: str,
                                 rmvpe_gpu_config: str) -> str:
        """调用 `/train_extract_f0_feature` — 提取音高与特征。"""
        return self.predict(
            gpu_indices,
            cpu_processes,
            f0_algorithm,
            f0_guidance,
            experiment_name,
            version,
            rmvpe_gpu_config,
            api_name="/train_extract_f0_feature"
        )

    def train_start(self,
                    experiment_name: str,
                    target_sample_rate: str,
                    f0_guidance: str,
                    speaker_id: int,
                    save_every_epoch: int,
                    total_epoch: int,
                    batch_size: int,
                    save_only_latest: str,
                    g_pretrain_path: str,
                    d_pretrain_path: str,
                    gpu_indices: str,
                    cache_training_set: str,
                    save_final_model: str,
                    version: str) -> str:
        """调用 `/train_start` — 开始训练（单卡或多卡）。"""
        return self.predict(
            experiment_name,
            target_sample_rate,
            f0_guidance,
            speaker_id,
            save_every_epoch,
            total_epoch,
            batch_size,
            save_only_latest,
            g_pretrain_path,
            d_pretrain_path,
            gpu_indices,
            cache_training_set,
            save_final_model,
            version,
            api_name="/train_start"
        )

    def train_start_all(self,
                        experiment_name: str,
                        target_sample_rate: str,
                        f0_guidance: str,
                        input_folder: str,
                        speaker_id: int,
                        cpu_processes: int,
                        f0_algorithm: str,
                        save_every_epoch: int,
                        total_epoch: int,
                        batch_size: int,
                        save_only_latest: str,
                        g_pretrain_path: str,
                        d_pretrain_path: str,
                        gpu_indices: str,
                        cache_training_set: str,
                        save_final_model: str,
                        version: str,
                        rmvpe_gpu_config: str) -> str:
        """调用 `/train_start_all` — 完整训练流程（预处理 + 提取 + 训练）。"""
        return self.predict(
            experiment_name,
            target_sample_rate,
            f0_guidance,
            input_folder,
            speaker_id,
            cpu_processes,
            f0_algorithm,
            save_every_epoch,
            total_epoch,
            batch_size,
            save_only_latest,
            g_pretrain_path,
            d_pretrain_path,
            gpu_indices,
            cache_training_set,
            save_final_model,
            version,
            rmvpe_gpu_config,
            api_name="/train_start_all"
        )

    # ------------------------------------------------------------------
    # 模型管理接口（ckpt 操作、导出）
    # ------------------------------------------------------------------

    def ckpt_merge(self,
                   model_a_path: str,
                   model_b_path: str,
                   weight_a: float,
                   target_sample_rate: str,
                   f0_guidance: str,
                   model_info: str,
                   output_name: str,
                   version: str) -> str:
        """调用 `/ckpt_merge` — 合并两个模型 checkpoint。"""
        return self.predict(
            model_a_path,
            model_b_path,
            weight_a,
            target_sample_rate,
            f0_guidance,
            model_info,
            output_name,
            version,
            api_name="/ckpt_merge"
        )

    def ckpt_modify(self,
                    model_path: str,
                    model_info: str,
                    output_name: str = "") -> str:
        """调用 `/ckpt_modify` — 修改模型 checkpoint 的信息。"""
        return self.predict(
            model_path,
            model_info,
            output_name,
            api_name="/ckpt_modify"
        )

    def ckpt_show(self, model_path: str) -> str:
        """调用 `/ckpt_show` — 显示模型 checkpoint 的信息。"""
        return self.predict(
            model_path,
            api_name="/ckpt_show"
        )

    def ckpt_extract(self,
                     model_path: str,
                     output_name: str,
                     target_sample_rate: str,
                     f0_guidance: str,
                     model_info: str,
                     version: str) -> str:
        """调用 `/ckpt_extract` — 从 checkpoint 提取并另存为新文件。"""
        return self.predict(
            model_path,
            output_name,
            target_sample_rate,
            f0_guidance,
            model_info,
            version,
            api_name="/ckpt_extract"
        )

    def export_onnx(self, rvc_model_path: str, onnx_output_path: str) -> Dict[str, Any]:
        """调用 `/export_onnx` — 将 RVC 模型导出为 ONNX 格式。"""
        return self.predict(
            rvc_model_path,
            onnx_output_path,
            api_name="/export_onnx"
        )

    # ------------------------------------------------------------------
    # 通用调用接口
    # ------------------------------------------------------------------

    def predict(self, *args: Any, api_name: str = None, fn_index: Optional[int] = None, headers: Optional[Dict[str, str]] = None, **kwargs: Any) -> Any:
        """通用接口：直接调用指定的 `api_name` 端点。

        首先尝试使用 `gradio_client.Client.predict`（或内部 submit）。
        如果客户端抛出 `ValueError("Unknown protocol: ws")`（在当前环境下常见），
        则回退到使用 HTTP POST 直接请求服务端的 `/api/predict` 接口。

        注意：回退实现对位置参数（`args`）的支持是完整的；对关键字参数（`kwargs`）
        的支持会尝试根据服务端参数顺序构造参数列表，但在极少数复杂用法下可能需要
        手动调用并传入位置参数。
        """
        try:
            return self._client.predict(*args, api_name=api_name, **kwargs)
        except ValueError as e:
            msg = str(e)
            if "Unknown protocol: ws" not in msg:
                raise

            # 回退路径：调用 HTTP /api/predict
            try:
                # 尝试推断 fn_index（复用 gradio_client 的内部方法）
                inferred = None
                try:
                    inferred = self._client._infer_fn_index(api_name, fn_index)
                except Exception:
                    inferred = fn_index if fn_index is not None else 0

                endpoint = None
                try:
                    endpoint = self._client.endpoints[inferred]
                except Exception:
                    endpoint = None

                # 构造 data 列表：优先使用位置参数；若只有 kwargs，则尝试按 endpoint 参数顺序排列
                data_list = list(args)
                if not data_list and kwargs and endpoint is not None:
                    try:
                        params_info = getattr(endpoint, "parameters_info", None)
                        if params_info:
                            ordered = []
                            for p in params_info:
                                # 参数信息可能是 dict 或对象
                                name = None
                                if isinstance(p, dict):
                                    name = p.get("name")
                                else:
                                    name = getattr(p, "name", None)

                                if name and name in kwargs:
                                    ordered.append(kwargs[name])
                                else:
                                    ordered.append(None)
                            data_list = ordered
                    except Exception:
                        data_list = list(kwargs.values())

                post_url = f"{self.base_url}/api/predict"
                hdrs = headers or {}
                # Gradio server expects JSON payload with `data` (list) and `fn_index`
                payload = {"data": data_list, "fn_index": inferred}
                resp = requests.post(post_url, json=payload, headers=hdrs, timeout=60)
                resp.raise_for_status()
                j = resp.json()
                # Gradio 返回结构通常在 `data` 字段内
                if isinstance(j, dict) and "data" in j:
                    return j["data"]
                return j
            except Exception:
                # 若回退也失败，则原样抛出最初的错误以便上层可见
                raise


__all__ = ["RVCClient"]
