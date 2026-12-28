"""Local model selection for PuLID. Imports stay on their execution paths."""
import os
from pathlib import Path
import folder_paths
from ._offline_memory import check_allocation


def required(path, parameter):
    if not path or not Path(path).is_file() or Path(path).stat().st_size == 0:
        raise FileNotFoundError(f"PuLID {parameter} 缺少本地权重 {path}。请在镜像部署时提供非空的已授权模型，节点不会联网下载。")
    return str(path)


def checkpoint(pulid_file):
    path = folder_paths.get_full_path("pulid", pulid_file) if pulid_file else None
    if not path:
        raise FileNotFoundError(f"PuLID pulid_file={pulid_file!r} 未找到，请将对应权重放入 {folder_paths.get_folder_paths('pulid')} 并刷新列表，例如 pulid_v1.1.safetensors。")
    required(path, "pulid_file")
    check_allocation(2 * os.stat(path).st_size, "cpu", "PuLID pulid_file")
    return path


def insightface(root, provider):
    folder = Path(root) / "models" / "antelopev2"
    files = [p for p in folder.glob("*.onnx") if p.is_file() and p.stat().st_size]
    if len(files) < 2:
        raise FileNotFoundError(f"PuLID provider={provider} 需要本地 InsightFace antelopev2 检测和识别权重。请检查 {folder} 中的 ONNX 文件，例如 scrfd_10g_bnkps.onnx 和 glintr100.onnx。")
    try:
        from insightface.app import FaceAnalysis
        import onnxruntime
    except (ImportError,OSError) as exc:
        raise RuntimeError(f"PuLID provider={provider} 需要与镜像匹配的 insightface 和 onnxruntime，缺少 {exc}。请在构建镜像时离线安装。") from exc
    selected = provider + 'ExecutionProvider'
    if selected not in onnxruntime.get_available_providers():
        raise RuntimeError(f"PuLID provider={provider} 不可用，请检查 ONNX Runtime 执行提供程序。当前可用 {onnxruntime.get_available_providers()}。")
    model = FaceAnalysis(name="antelopev2",root=root,providers=[selected])
    if not {"detection","recognition"}.issubset(model.models):
        raise RuntimeError(f"请检查 {folder}，缺少 antelopev2 检测或识别模型。")
    model.prepare(ctx_id=0,det_size=(640,640))
    return model


def eva_model():
    name = "EVA02_CLIP_L_336_psz14_s6B.pt"
    root = Path(folder_paths.models_dir)
    path = folder_paths.get_full_path("text_encoders", name) if "text_encoders" in folder_paths.folder_names_and_paths else None
    if not path and (root/"clip"/name).is_file():
        path = root/"clip"/name
    if not path:
        try:
            from huggingface_hub import try_to_load_from_cache
            cached = try_to_load_from_cache("QuanSun/EVA-CLIP",name)
            if isinstance(cached,str):
                path = cached
        except ImportError:
            pass
    path = required(path or root/"clip"/name, "eva_clip（也可放入 models/text_encoders）")
    check_allocation(os.stat(path).st_size * 3, "cpu", "EVA02-CLIP-L-14-336")
    try:
        from .eva_clip.factory import create_model_and_transforms
        from .eva_clip.constants import OPENAI_DATASET_MEAN, OPENAI_DATASET_STD
    except (ImportError,OSError) as exc:
        raise RuntimeError(f"PuLID eva_clip 无法导入 {exc}，请核对镜像中的 timm、ftfy、regex 与 torchvision 离线依赖。") from exc
    model,_,_ = create_model_and_transforms('EVA02-CLIP-L-14-336',path,force_custom_clip=True)
    return model, OPENAI_DATASET_MEAN, OPENAI_DATASET_STD


def face_assets(root, standard=False):
    names = ["detection_Resnet50_Final.pth", "parsing_bisenet.pth"]
    if standard:
        names.append("parsing_parsenet.pth")
    for name in names:
        required(Path(root)/name, "facexlib")
    return str(root)
