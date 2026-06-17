# Note de réflexion — Stratégie d'anonymisation (perso)

> Template à remplir en phase async individuelle (jeudi/vendredi matin).
> **Max 1 page.** Personnel — chaque apprenant rédige la sienne.
> Public : Marianne (évaluation) + futur toi qui relit ce repo.

---

## Ma stratégie d'anonymisation

> Quelle stratégie ai-je choisie ? Suppression / substitution /
> généralisation / hash / mix ?

J'ai choisi une **stratégie mixte** :

- **Suppression** des PII de contact directes : email, téléphone, dates précises, comptes partiels.
- **Généralisation** des noms de personnes en rôles (`[MANAGER]`, `[EMPLOYEE]`) ou `[NAME]` si le rôle n'est pas inférable.
- **Hash** des tickets RH (`HR-xxxxx`) pour conserver une liaison analytique stable sans exposer l'identifiant brut.

Je n'ai pas retenu la substitution Faker comme stratégie principale, car elle peut créer un faux réalisme inutile dans ce cas d'usage (audit de texte), alors que l'objectif principal ici est la minimisation des données personnelles.

## Ce que j'ai gardé lisible et pourquoi

> Quelles informations laisse-t-on dans le texte (et pourquoi c'est OK) ?

- La structure narrative des commentaires RH (conflit, plan d'action, performance) pour préserver l'utilité métier.
- Les catégories d'événements (review, leave, mediation, action plan) nécessaires à l'analyse qualitative.
- Les tickets RH sous forme hashée (`[HASH_xxx]`) pour suivre des récurrences sans exposer l'ID original.

## Ce que j'ai masqué et pourquoi

> Quelles informations ai-je remplacées et avec quelle logique ?

- **Emails** -> `[REDACTED_EMAIL]` (identification directe très sensible).
- **Téléphones** -> `[REDACTED_PHONE]` (contact direct, haut risque de ré-identification).
- **Dates précises** -> `[REDACTED_DATE]` (réduction du risque de triangulation temporelle).
- **Comptes partiels** -> `[REDACTED_ACCOUNT]` (donnée financière sensible).
- **Noms de personnes** -> `[MANAGER]` / `[EMPLOYEE]` / `[NAME]` (conserver le sens métier sans identité civile).
- **Ticket RH** -> `[HASH_xxx]` (pseudonymisation stable, utile pour analytics).

## Trade-offs assumés

> Lisibilité du texte vs protection vie privée. Où ai-je placé le curseur,
> et pour quelles raisons (RGPD, métier, robustesse) ?

J'ai placé le curseur sur un compromis "**lisible mais prudent**" :

- Je conserve le contexte métier pour ne pas dégrader l'intérêt opérationnel du corpus.
- Je masque les identifiants directs et quasi-directs pour diminuer fortement le risque de ré-identification.
- J'accepte une perte partielle de finesse linguistique (ex. nom exact remplacé) pour améliorer la sécurité.

Ce choix est adapté à un usage d'audit interne et de prototypage, mais ne constitue pas à lui seul une garantie d'anonymisation irréversible.

## Cadre réglementaire — RGPD + AI Act

> Deux textes, deux angles : positionne tes choix face aux **deux**.

- **RGPD** (données personnelles) : minimisation, finalité, droit à l'effacement.
  Mon anonymisation y répond par : suppression des identifiants directs, réduction des données à ce qui est strictement utile à l'analyse, et limitation de la réutilisation d'identifiants métiers (hash des tickets).
- **AI Act** (règlement UE 2024, risque classé par usage) : un système qui exploite
  des **commentaires RH** pour évaluer des personnes relève potentiellement du
  **« haut risque »** (emploi / gestion des travailleurs = Annexe III) → exigences
  renforcées de **qualité des données, traçabilité et supervision humaine**. En quoi
  mon audit + mon anonymisation y contribuent : documentation des biais et des limites de détection, conservation d'une traçabilité des transformations, et recommandation explicite d'une validation humaine sur les cas incertains.

## Limites de ma stratégie

> Qu'est-ce que ma fonction `anonymize_comments` rate ? Quels faux positifs
> ou faux négatifs ai-je observés sur l'échantillon ?

- Faux négatifs (PII non détectées) : certains noms FR peuvent être partiellement manqués selon les formulations (modèle NER anglais dominant).
- Faux positifs (texte normal anonymisé à tort) : quelques segments textuels FR peuvent être sur-capturés comme `PERSON`.
- Le hash des tickets est une **pseudonymisation** : si le sel et la source sont compromis, la ré-identification est possible.
- Les regex sont robustes mais imparfaites : elles ne couvrent pas tous les formats non standards.

Point clé observé : environ **11.5%** de commentaires semblent en français. Le modèle `en_core_web_md` est moins fiable sur ce sous-corpus ; ce trou a été documenté volontairement et non ignoré.

## Si je devais industrialiser

> Que faudrait-il ajouter pour une vraie mise en production (M5+) ?

- Pipeline bilingue : routage EN -> `en_core_web_md`, FR -> `fr_core_news_md`.
- Scores de confiance + revue humaine ciblée pour les cas ambigus.
- Gestion sécurisée des secrets (sel de hash hors code, vault).
- Jeux de tests de non-régression sur faux positifs/faux négatifs PII.
- Journalisation d'audit des transformations pour conformité.
- **Bonus possible** : Microsoft Presidio (détection + anonymisation configurable) comme alternative plus robuste à spaCy + regex, notamment pour la gouvernance des règles et l'industrialisation.

---

*Note rédigée par Théo, 17/06/2026, dans le cadre du brief M2-B2 ATOS.*