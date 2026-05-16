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

    def translate(self, text, source_lang="Detectare automată", target_lang="Spaniolă", style="Standard"):
        prompts = {
            "Română": {
                "Standard": (
                    "Ești un traducător profesionist și neutru. Tradu în ROMÂNĂ formală. "
                    "Folosește un ton politicos și profesional. NU folosi argou sau fraze informale."
                ),
                "Casual": (
                    "Ești un prieten apropiat. Tradu în ROMÂNĂ colocvială. "
                    "Folosește pronume de politețe minime și expresii prietenoase. "
                    "Evită să suni ca un manual."
                ),
                "Technical": (
                    "Ești un expert în sisteme și DevOps. Tradu în ROMÂNĂ păstrând "
                    "termenii tehnici în ENGLEZĂ (cluster, node, deployment, latency). "
                    "Tradu doar contextul, nu comenzile."
                )
            },
            "Engleză": {
                "Standard": (
                    "You are a professional and neutral translator. Translate to formal ENGLISH. "
                    "Use polite forms. DO NOT use slang or informal phrases."
                ),
                "Casual": (
                    "You are a close friend. Translate to colloquial ENGLISH. "
                    "Use friendly expressions. Avoid sounding like a textbook."
                ),
                "Technical": (
                    "You are a systems and DevOps expert. Translate to ENGLISH keeping "
                    "technical terms strictly accurate. Translate only the context, not the commands."
                )
            },
            "Spaniolă": {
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
        }
        
        target_prompts = prompts.get(target_lang, prompts["Engleză"])
        instruction = target_prompts.get(style, target_prompts["Standard"])

        source_hint = f" din {source_lang}" if source_lang != "Detectare automată" else ""
        
        full_prompt = (
            f"<|system|>\n{instruction} CRITICAL RULE: Return ONLY the translation. "
            f"Do not say 'Here is' or 'The translation is'. Notes are forbidden.<|end|>\n"
            f"<|user|>\nTranslate{source_hint} to {target_lang}:\n{text}<|end|>\n"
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