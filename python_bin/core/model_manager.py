import os
from huggingface_hub import hf_hub_download

# Dezactivăm progresul vizual care crapă în modul silent
os.environ["HF_HUB_DISABLE_PROGRESS_BAR"] = "1"

MODELS = {
    "Light": {
        "repo": "microsoft/Phi-3-mini-4k-instruct-gguf",
        "file": "Phi-3-mini-4k-instruct-q4.gguf"
    },
    "Massive": {
        "repo": "lmstudio-community/Meta-Llama-3-8B-Instruct-GGUF",
        "file": "Meta-Llama-3-8B-Instruct-Q4_K_M.gguf"
    }
}

def download_model(model_type="Light"):
    base_path = os.path.dirname(os.path.abspath(__file__))
    root_path = os.path.dirname(base_path)
    model_dir = os.path.join(root_path, "models")
    
    if not os.path.exists(model_dir):
        os.makedirs(model_dir)
        
    model_info = MODELS[model_type]
    target_path = os.path.join(model_dir, model_info["file"])
    
    if os.path.exists(target_path):
        return target_path
    
    return hf_hub_download(
        repo_id=model_info["repo"],
        filename=model_info["file"],
        local_dir=model_dir,
        local_dir_use_symlinks=False
    )