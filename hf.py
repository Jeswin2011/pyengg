import config
from huggingface_hub import InferenceClient

MODELS = getattr(config, "HF_MODELS", ["meta-llama/Llama-3.1-8B-Instruct"])

def generate_response(prompt:str, temperature:float=0.3, max_tokens: int=512)->str:
    key=getattr(config,"GROQ_API_KEY",None)
    if not key:
        return "Error: api for groq is missiing"
    c=OpenAI(api_key=key,base_url=GROQ_URL)

    last_err=None
    for m in MODELS:
        try:
            r=c.chat.completions.create(
                model=m,
                messages=[{"role":"user","content":prompt}],
                temperature=temperature,
                max_tokens=max_tokens
            )
            return r.choices[0].message.content
        
        except Exception as e:
            last_err=e
    return(
        "GROQ model failed\n"
        f"Tried models:{MODELS}\n"
        "Fix it \n"
        "1. Swith to hf by importing hf.py in main.py or \n"
        "2. Replace groq modle in groq.py \n"
        f"Details: {type(last_err).name}:{last_err}"
    )