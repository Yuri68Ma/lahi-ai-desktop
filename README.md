# lahi-ai-desktop

## Survival & Human Knowledge

[Module de bibliothèque multimédia](survival.html). Ouvrir via un serveur HTTP local ou HTTPS pour le stockage navigateur. Le catalogue inclut les 14 sources et permet d'importer des fichiers locaux (100 Mio par fichier). Les ZIM restent dans Kiwix. La fonction Copier le contexte permet de transférer manuellement un extrait à une IA locale. Le bouton de transfert Mobile nécessite l'application mobile, absente de ce dépôt. Aucun corpus complet ni moteur desktop n'est installé dans ce dépôt.

## Recherche documentaire locale

Le module HTML comporte une recherche lexicale. Pour les PDF et archives ZIM disposant d’un index, utiliser `local_knowledge.py` (Python 3.10+). Installer facultativement `pypdf` et `libzim` dans un environnement virtuel pendant une connexion Internet ; disponibilité de libzim selon plateforme. Le programme parcourt un dossier choisi, cite les fichiers/pages/articles et peut transmettre les passages à Ollama sur localhost uniquement. Exemple PowerShell :

```powershell
python -m venv .venv
.venv\Scripts\python.exe -m pip install pypdf libzim
.venv\Scripts\python.exe local_knowledge.py 'D:\LAHI-Knowledge' 'filtration eau' --model qwen2.5:3b
```

Sans `--model`, les extraits sont affichés sans inférence. Aucun OCR, index persistant ni recherche sémantique. Les fichiers non lisibles sont signalés. Les documents volumineux restent hors Git. Le guide `knowledge-guide.html` contient les sources d’acquisition et trois plans cotés indicatifs. Aucun téléchargement intégral ni test réel d'inférence n'est revendiqué.
