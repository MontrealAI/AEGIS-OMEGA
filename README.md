# 🛡️♾️ AEGIS Ω — Superintelligent Cyber Resilience
## MONTREAL.AI · Démonstrateur v0.1 · 22 décembre 2026

**Mission :** faire évoluer les systèmes critiques tout en préservant les garanties qui les rendent dignes de confiance. Ne pas confondre l'intelligence qui recommande un changement avec l'autorité qui l'approuve.

> Anticiper → Préserver → Rétablir → Vérifier → Évoluer.

## Démonstrateur réalisé

Ce premier noyau expérimental évalue une proposition de modification selon sept propriétés :
1. L'état de référence (historique, droits, obligations) est préservé.
2. L'identité de l'artefact candidat correspond à la référence.
3. Au moins trois domaines de disponibilité distincts sont représentés sur les quatre domaines fictifs.
4. Au moins deux examinateurs distincts figurent dans les données de test.
5. Une autorisation est enregistrée.
6. Une preuve de récupération est déclarée valide.
7. Une preuve de non-régression est déclarée valide.

Le résultat « ELIGIBLE_FOR_REVIEW » est uniquement une décision expérimentale de recevabilité. Il n'active rien. Toute propriété manquante entraîne HOLD.

Les identités, attestations, domaines et références sont des données entièrement fictives. SHA-256 sert à comparer les identités des objets, pas à signer ou authentifier un opérateur. Les booléens d'évidence ne sont pas des signatures ni de vraies attestations. Le programme ne lit aucune infrastructure et ne dispose d'aucune action de déploiement.

## Exécuter ce laboratoire local

Python 3.12 ; bibliothèque standard exclusivement ; aucun service externe ni identifiants.

```sh
python3 -B -m unittest -v
python3 -B aegis.py
```

Les 14 tests unitaires et la campagne exhaustive de 4 096 combinaisons ont été exécutés dans un environnement isolé. Les 20 combinaisons admissibles correspondent à la spécification du modèle, et les 4 076 autres sont mises en attente. L'oracle indépendant de la fonction de décision a donné zéro divergence. Le comparateur volontairement incomplet qui ne regarde que la disponibilité accepterait 1 280 combinaisons, dont 1 260 non recevables suivant les propriétés imposées. Ce comparateur illustre une différence de politique, pas un gain mesuré par rapport à un véritable produit de cybersécurité.

Les résultats complets sont dans RESULTS.json. Ce test est un contrôle de conformité fini sur des cas construits ; il ne démontre ni sécurité en production, ni résistance quantique, ni supériorité commerciale, ni intelligence autonome.

## Architecture cible

- **Inventaire de confiance** : représentations des dépendances, propriétés critiques, provenance et domaines de défaillance sur les systèmes autorisés.
- **Moteur de recommandations défensives** : propose des améliorations avec un coût, un périmètre et des propriétés à préserver ; aucune autorité d'exécution.
- **Vérification indépendante** : valide les attestations de provenance, les modèles de non-régression, le maintien des droits et la récupération dans un environnement de laboratoire.
- **Autorité et journal vérifiables** : décisions liées aux versions et aux preuves ; séparation des privilèges et validation humaine des changements critiques.
- **Agilité cryptographique** : préparer les migrations vers les normes post-quantiques documentées, tester la compatibilité et la récupération ; ne pas inventer de primitive cryptographique.
- **Continuité** : preuve de restauration du même état sur des données non sensibles ; absence d'état ou mauvais état signalés explicitement.

## Prochaine expérience utile

Avant toute intégration dans SOVEREIGN Ω, utiliser une fixture isolée et sans valeur, une identité de réseau distincte et des données fictives. Évaluer une véritable restauration de données et un changement logiciel vérifié par un second processus, sans action sur la chaîne réelle. Comparer un système de contrôle classique et un système avec vérification explicite à coûts et propriétés équivalents. Mesurer les cas valides acceptés, refus injustifiés, erreurs non détectées, durée de récupération, reproductibilité et coût total. Publier les résultats négatifs autant que les positifs. Une preuve d'un cas borné ne garantit pas tous les environnements.

## Produit initial

Un dossier de cyberrésilience vérifiable pour les équipes responsables de logiciels critiques : preuve de continuité, de provenance et de réversibilité d'une mise à niveau. Il peut devenir un service récurrent si les clients constatent une réduction réelle du coût et du risque des changements. Aucun client, revenu ou avantage économique n'est établi par ce démonstrateur.

## Référentiels

- NIST SP 800-160 Vol. 2 Rev. 1, Developing Cyber-Resilient Systems : https://csrc.nist.gov/pubs/sp/800/160/v2/r1/final
- NIST Crypto Agility : https://csrc.nist.gov/Projects/crypto-agility
- NIST IR 8547, Transition to Post-Quantum Cryptography Standards : https://csrc.nist.gov/news/2026/transition-to-pqc-standards-nist-ir-8547

## English summary

AEGIS Ω is a defensive research prototype for evidence-gated system evolution. This version exhaustively checks a small synthetic acceptance policy and contains no network, operational credentials, active deployment, or live-chain integration. It is not a security product or a cryptographic authentication implementation.
