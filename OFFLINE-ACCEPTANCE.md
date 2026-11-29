# LAHI AI — OFFLINE FIRST : critères de réception obligatoires

Ce document fixe une politique de publication proposée pour LAHI AI. Il ne constitue ni une certification ni un résultat de test. Scénario de référence : rupture durable des réseaux, zéro dépense après rupture. Préparer les composants et contenus avant la crise.

## Exigences bloquantes

| ID | Exigence | Test de réception | État initial |
|---|---|---|---|
| OFF-01 | Démarrage à froid sans réseau | Redémarrer l'appareil préparé, couper Wi-Fi et réseau mobile, ouvrir LAHI | Non validé sur appareils physiques |
| OFF-02 | Inférence locale | Recharger un modèle préparé, générer une réponse non prédéfinie sans réseau | Non validé |
| OFF-03 | Bibliothèque indépendante du modèle | Arrêter le moteur, lire les fiches vitales, images et plans présents | Validation partielle, corpus incomplet |
| OFF-04 | Recherche documentaire | Rechercher un sujet et retrouver une source locale identifiable | Recherche lexicale existante, couverture à vérifier |
| OFF-05 | Aucun appel distant indispensable | Bloquer tout trafic non local, tester toutes les fonctions essentielles; auditer les tentatives de connexion | Non validé |
| OFF-06 | Restauration | Restaurer sur copie de test après corruption, y compris moteur, poids, documents et préférences | Recovery partiel |
| OFF-07 | Nouvelle installation hors réseau | Utiliser un support local préparé sur un appareil compatible; aucun téléchargement | Non validé; contraintes iOS distinctes |
| OFF-08 | Énergie limitée | Mesurer Wh consommés en lecture, recherche et inférence sur matériel de référence | Non mesuré |
| OFF-09 | Basculement et panne | Provoquer une panne du modèle/service, délai maximal de repli, vérifier lecture documentaire | Non validé |
| OFF-10 | Durabilité | Tester à 24 h, 7 jours puis 30 jours hors ligne, redémarrages inclus | Non validé |
| OFF-11 | Accessibilité novice | Un novice retrouve une procédure vitale sans assistance ni IA | Non validé |
| OFF-12 | Intégrité et stockage | Inventorier taille réelle, licences, empreintes, versions et copies indépendantes | Partiel |

## Architecture cible
- Niveau A : guide vital imprimable et bibliothèque statique sans IA.
- Niveau B : recherche locale indexée, documents et médias embarqués.
- Niveau C : modèle principal quantifié, modèle de secours facultatif; moteur strictement local.
- Niveau D : copie indépendante de l'application, dépendances, installateurs autorisés, modèles et corpus, avec restauration sélective et contrôle d'intégrité.
- Préparation avant crise : télécharger puis vérifier les éléments sur le matériel cible. L'installation initiale peut nécessiter Internet; la réinstallation hors ligne dépend du système, des permissions et du support préparé. Une PWA iOS n'est pas une garantie de réinstallation hors ligne et son stockage peut être évincé.
- En fonctionnement : privilégier la lecture statique lorsque l'énergie est faible; ne jamais mettre en danger une personne pour maintenir l'appareil.

## Validation et publication
Chaque test doit être enregistré avec version, appareil, système, procédure, résultat, mesure et preuve. Un statut inconnu vaut non validé. Aucune version ne doit être présentée comme prête pour la survie si un critère essentiel applicable échoue ou n'a pas été testé. Les contraintes par plateforme doivent être explicites. Le build GitHub réussi n'est pas une preuve d'autonomie. Aucun téléchargement ni test physique n'est effectué par ce document. Une CI bloquante et les essais matériels restent à implémenter.
