#!/usr/bin/env python3
"""LAHI local recovery — Python 3.10+, standard library only."""
import argparse, hashlib, json, os, shutil, tempfile
from pathlib import Path
from datetime import datetime, timezone

FILES=("README.md","survival.html","survival-workshop.html","lahi-power.html","knowledge-guide.html","knowledge-search.js","local_knowledge.py","lahi-community.html","lahi-foundry.html","autonomy-doctrine.html","start-here.html","lahi-shield.html","atlas-schemas.html","lahi-lathe.html","recovery.html","engine_health.py","recover_local.py","start-recovery.ps1")
def digest(p):
    with p.open("rb") as f:
        h=hashlib.sha256()
        for b in iter(lambda:f.read(1024*1024),b""): h.update(b)
        return h.hexdigest()
def checked(root,name):
    p=root/name
    if p.is_symlink(): raise RuntimeError("Lien symbolique refusé: "+str(p))
    return p
def snapshot(root,base):
    if base==root or root in base.parents: raise ValueError("Sauvegarde hors dossier application requise")
    base.mkdir(parents=True,exist_ok=True)
    stamp=datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")
    dest=base/stamp
    dest.mkdir()
    try:
        manifest={}
        for name in FILES:
            p=checked(root,name)
            if not p.is_file(): raise FileNotFoundError(p)
            target=dest/name
            shutil.copy2(p,target)
            if digest(p)!=digest(target): raise RuntimeError("Fichier modifié pendant copie: "+name)
            manifest[name]=digest(target)
        (dest/"manifest.json").write_text(json.dumps(manifest,indent=2),encoding="utf-8")
        return dest
    except Exception:
        shutil.rmtree(dest)
        raise
def verify(backup):
    m=json.loads(checked(backup,"manifest.json").read_text(encoding="utf-8"))
    if not isinstance(m,dict) or set(m)!=set(FILES): raise ValueError("Manifeste incompatible")
    for name,h in m.items():
        p=checked(backup,name)
        if not p.is_file() or digest(p)!=h: raise ValueError("Sauvegarde corrompue: "+name)
    return m
def recover(root,backup,repair=False):
    m=verify(backup)
    for name,h in m.items():
        p=checked(root,name)
        if p.exists() and not p.is_file(): raise RuntimeError("Destination non régulière: "+name)
        if p.is_file() and digest(p)==h: continue
        print("Absent ou différent:",name)
        if not repair: continue
        quarantine=root/"recovery-quarantine"
        if quarantine.is_symlink(): raise RuntimeError("Quarantaine non sûre")
        quarantine.mkdir(exist_ok=True)
        if p.exists():
            stamp=datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")
            shutil.copy2(p,quarantine/(stamp+"-"+name))
        fd,tmp=tempfile.mkstemp(prefix=".lahi-repair-",dir=root)
        os.close(fd)
        try:
            shutil.copy2(backup/name,tmp)
            if digest(Path(tmp))!=h: raise ValueError("Copie non conforme")
            os.replace(tmp,p)
        finally:
            if os.path.exists(tmp): os.unlink(tmp)
        print("Restauré:",name)
    print("Contrôle terminé. Les données et modèles utilisateur ne sont pas modifiés.")
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("action",choices=["snapshot","check","repair"])
    p.add_argument("root",type=Path)
    p.add_argument("backup",type=Path,help="Dossier parent pour snapshot; dossier horodaté pour check/repair")
    a=p.parse_args()
    root=a.root.resolve(); backup=a.backup.resolve()
    if not root.is_dir(): p.error("Dossier application introuvable")
    if a.action=="snapshot": print("Copie:",snapshot(root,backup))
    else: recover(root,backup,a.action=="repair")
if __name__=="__main__": main()
