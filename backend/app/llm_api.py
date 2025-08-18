import logging
import time
import requests
from transformers import AutoTokenizer, AutoModelForCausalLM

logger = logging.getLogger("llm_api")
logger.setLevel(logging.INFO)
handler = logging.StreamHandler()
formatter = logging.Formatter("[%(asctime)s] %(levelname)s - %(message)s")
handler.setFormatter(formatter)
logger.addHandler(handler)

tokenizer = AutoTokenizer.from_pretrained("bigscience/bloom-560m")
model = AutoModelForCausalLM.from_pretrained("bigscience/bloom-560m")

def retry(func, retries=3, delay=1):
    for i in range(retries):
        try:
            return func()
        except Exception as e:
            logger.warning(f"Attempt {i+1} failed: {e}")
            time.sleep(delay)
    raise Exception("All retries failed")

def call_llm(api_name, prompt, max_tokens=200, temperature=0.7, top_p=0.9):
    if api_name == "proprietary":
        def generate_proprietary():
            inputs = tokenizer(prompt, return_tensors="pt")
            outputs = model.generate(
                **inputs,
                max_new_tokens=max_tokens,
                temperature=temperature,
                do_sample=True,
                top_p=top_p,
                repetition_penalty=1.2
            )
            text = tokenizer.decode(outputs[0], skip_special_tokens=True)
            logger.info("Proprietary LLM generated text")
            return text
        return retry(generate_proprietary)
    elif api_name == "gemini":
        def generate_gemini():
            response = requests.post(
                "https://api.gemini.example.com/v1/generate",
                json={"prompt": prompt, "max_tokens": max_tokens},
                timeout=5
            )
            if response.status_code == 200:
                logger.info("Gemini LLM generated text")
                return response.json().get("text", "")
            else:
                raise Exception(f"Gemini API error {response.status_code}")
        return retry(generate_gemini)
    elif api_name == "meta_ai":
        def generate_meta():
            response = requests.post(
                "https://api.metaai.example.com/generate",
                json={"prompt": prompt, "max_tokens": max_tokens},
                timeout=5
            )
            if response.status_code == 200:
                logger.info("Meta AI LLM generated text")
                return response.json().get("text", "")
            else:
                raise Exception(f"Meta AI API error {response.status_code}")
        return retry(generate_meta)
    else:
        logger.error(f"Unknown API: {api_name}")
        return "API inconnue"
