import psutil
import platform
import subprocess

def get_system_specs():
    ram_gb = round(psutil.virtual_memory().total / (1024**3), 1)
    has_gpu = False
    try:
        subprocess.check_output('nvidia-smi', shell=True, stderr=subprocess.STDOUT)
        has_gpu = True
    except:
        has_gpu = False
        
    return {"ram": ram_gb, "gpu": has_gpu, "os": platform.system()}

def suggest_model(specs):
    # Cu 48GB RAM, poți rula Llama-3 (Massive) fără probleme pe CPU
    if specs['ram'] >= 16:
        return "Massive (Llama-3-8B)", "Q4_K_M"
    else:
        return "Light (Phi-3-Mini)", "Q4_K_M"