import os

def _get_comfy_root() -> str:
    try:
        import folder_paths
        base = getattr(folder_paths, "base_path", None)
        if base:
            return base
    except Exception:
        pass
    return os.getcwd()

def get_model_subfolders(models_dir: str = None) -> list:
    if models_dir is None:
        models_dir = os.path.join(_get_comfy_root(), "models")
    if not os.path.exists(models_dir):
        return []
    subfolders = [name for name in os.listdir(models_dir)
                  if os.path.isdir(os.path.join(models_dir, name))]
    subfolders.sort()
    priority = ["checkpoints", "clip", "diffusion_models", "vae", "loras", "controlnet"]
    prio_list = [p for p in priority if p in subfolders]
    non_prio = [f for f in subfolders if f not in priority]
    return prio_list + non_prio

def get_all_subfolders_flat(root_dir: str = None) -> list:
    """
    Fetch all folders inside the given root directory as a flat list.
    If no root directory is provided, defaults to the ComfyUI root directory.
    """
    if root_dir is None:
        root_dir = _get_comfy_root()
    if not os.path.exists(root_dir):
        return []
    subfolders = []
    for root, dirs, _ in os.walk(root_dir):
        for d in dirs:
            subfolders.append(os.path.relpath(os.path.join(root, d), root_dir))
    return subfolders
