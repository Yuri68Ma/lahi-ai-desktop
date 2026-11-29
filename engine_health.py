#!/usr/bin/env python3
"""LAHI: bounded local Ollama health checks; never pulls models."""
import argparse, json, os, shutil, subprocess, time
from urllib.request import Request, build_opener, ProxyHandler
from urllib.error import URLError

BASE="http://127.0.0.1:11434"
OPENER=build_opener(ProxyHandler({}))
def api(path,payload=None,timeout=5):
    data=None if payload is None else json.dumps(payload).encode()
    req=Request(BASE+path,data=data,headers={"Content-Type":"application/json"})
    with OPENER.open(req,timeout=timeout) as r:
        return json.load(r)
def models(start=False):
    try:
        return [m["name"] for m in api("/api/tags").get("models",[]) if isinstance(m.get("name"),str)]
    except (OSError,ValueError,KeyError):
        if not start: raise
    exe=shutil.which("ollama")
    if not exe: raise RuntimeError("Ollama absent du PATH : restaurer l'installation locale préparée.")
    env=dict(os.environ,OLLAMA_HOST="127.0.0.1:11434",OLLAMA_NO_CLOUD="1")
    subprocess.Popen([exe,"serve"],env=env,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
    for _ in range(8):
        time.sleep(1)
        try: return models(False)
        except (OSError,ValueError,KeyError): pass
    raise RuntimeError("Service local indisponible après tentative de démarrage.")
def local_candidates(names,preferred=None):
    # Only known local model families; no cloud IDs or embedding-only models.
    eligible=[n for n in names if n.split(":")[0] in {"llama3.2","qwen3","qwen3.5","qwen2.5","qwen2.5-coder","gemma3","gemma4"} and "cloud" not in n.lower()]
    order=["qwen3:0.6b","llama3.2:1b","qwen3.5:0.8b","qwen3:1.7b","qwen2.5-coder:1.5b","qwen2.5:3b"]
    return list(dict.fromkeys([n for n in [preferred]+order+eligible if n in eligible]))[:3]
def infer(messages,preferred=None,start=False,limit=256):
    try: names=models(start)
    except Exception as exc: return None,["Service : "+str(exc)]
    errors=[]
    for model in local_candidates(names,preferred):
        try:
            result=api("/api/chat",{"model":model,"messages":messages,"stream":False,"keep_alive":0,"options":{"num_predict":limit,"num_ctx":2048}},timeout=120)
            content=result.get("message",{}).get("content","")
            if not content.strip(): raise RuntimeError("Réponse vide")
            return {"model":model,"content":content},errors
        except Exception as exc: errors.append(model+": "+str(exc))
    return None,errors or ["Aucun modèle local compatible."]
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--model")
    p.add_argument("--start",action="store_true",help="Allow one local service start per check")
    a=p.parse_args()
    result,errors=infer([{"role":"user","content":"Réponds uniquement OK."}],a.model,a.start,8)
    print(json.dumps({"status":"inference_reussie" if result else "mode_documentaire","result":result,"errors":errors},ensure_ascii=False))
if __name__=="__main__": main()
