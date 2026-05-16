from llama_cpp import Llama
import os

class ChattyEngine:
    def __init__(self, model_path):
        # Setăm n_ctx la 4096 pentru a elimina majoritatea avertismentelor
        self.llm = Llama(
            model_path=model_path,
            n_ctx=4096,
            n_threads=6,
            verbose=False
        )

    def translate(self, text, target_lang, style="Standard"):
        # Definim regulile ca pe niște politici de grup (GPO) stricte
        prompts = {
            "Standard": (
                "Eres un traductor profesional y neutro. Traduce al ESPAÑOL formal. "
                "Usa 'usted' o formas corteses. NO uses jerga ni frases informales."
            ),
            "Casual": (
                "Eres un amigo cercano. Traduce al ESPAÑOL coloquial de España. "
                "Usa 'tú' y expresiones como 'vamos a', 'vale' o 'un momento'. "
                "Evita sonar como un libro de texto."
            ),
            "Technical": (
                "Eres un experto en sistemas y DevOps. Traduce al ESPAÑOL manteniendo "
                "los términos técnicos en INGLÉS (cluster, node, deployment, latency). "
                "Traduce solo el contexto, no los comandos."
            )
        }

        instruction = prompts.get(style, prompts["Standard"])
        
        # Prompt autoritar care interzice explicațiile
        full_prompt = (
            f"<|system|>\n{instruction} REGLA CRÍTICA: Devuelve ÚNICAMENTE la traducción. "
            f"No digas 'Aquí tienes' o 'La traducción es'. Prohibido dar notas.<|end|>\n"
            f"<|user|>\nTraduce al {target_lang}: {text}<|end|>\n"
            f"<|assistant|>\n"
        )
        
        response = self.llm(
            full_prompt,
            max_tokens=512,
            temperature=0.1, # Aproape de 0 pentru stabilitate, dar cu 0.1 pentru "gust"
            stop=["<|end|>", "Note:", "\n\n"],
            echo=False
        )
        
        return response["choices"][0]["text"].strip()