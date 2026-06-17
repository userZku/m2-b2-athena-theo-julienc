# Datasheet — Adult Income enrichi (Athéna RH v1.0.0)

> Document accompagnant le dataset livré à Athéna RH.
> **Modèle Gebru et al. (2018), 7 sections, 2 pages max.**
> Signée binôme.

**Auteurs** : Julien C, Théo
**Date** : 17 juin 2026
**Version** : 1.0.0

## 1. Motivation

> Pourquoi ce dataset existe ? Qui l'a créé ?

Dataset UCI Adult Census (1994) enrichi avec commentaires managers synthétiques pour simuler annotations RH d'Athéna. Objectif : audit éthique pilote visant à détecter et documenter disparités dans l'accès aux revenus >50K selon critères protégés (sexe, race). Création : Binôme M2-B2 ATOS (Théo + Julien C), juin 2026.

## 2. Composition

> Combien d'observations, quelles colonnes, types, distribution cible,
> **variables sensibles signalées explicitement**, + le résumé du
> verdict éthique (DI les plus problématiques).

| Aspect | Valeur |
|---|---|
| Nombre de lignes | 32 561 |
| Nombre de colonnes | 16 (14 features UCI + cible `income` + `manager_comments`) |
| Cible | `income` : `<=50K` (76.1%, n=24 741) / `>50K` (23.9%, n=7 820) |
| Distribution cible | Déséquilibrée : 76% classe négative, 24% classe positive |
| Variables sensibles | `sex` (2 cat.), `race` (5 cat.), `native_country` (agrégé USA/non-USA) |

**Schéma des colonnes** :

| Colonne | Type | Note |
|---|---|---|
| `age` | int | 17 — 90 |
| `workclass` | str | Statut de travail (9 modalités) |
| `education` | str | Diplôme (16 modalités) |
| `marital_status` | str | ⚠️ Sensible |
| `occupation` | str | Profession (15 modalités) |
| `relationship` | str | Position familiale (6 modalités) |
| `race` | str | ⚠️ Sensible (5 modalités) |
| `sex` | str | ⚠️ Sensible binaire |
| `capital_gain` / `capital_loss` | int | Très asymétriques (médiane 0) |
| `hours_per_week` | int | 1 — 99 |
| `native_country` | str | ⚠️ Sensible (40+ modalités) |
| `income` (cible) | str | `<=50K`, `>50K` |
| `manager_comments` | str | Texte libre **avec PII** — à anonymiser en async |

**Résumé verdict éthique** :

#### Biais détectés (règle des 80%) :

| Variable | DI | Groupe favorable | Taux (%) | Interprétation |
|---|---|---|---|---|
| **`sex`** | **0.358** | Homme | Femme: 10.9% / Homme: 30.6% | 🔴 **Critique** |
| **`race`** | **0.347** | Asian-Pac-Islander | Other: 9.2% / API: 26.6% | 🔴 **Critique** |
| `native_country` | 0.40 | USA | USA: 24.2% / non-USA: 9.8% | 🟡 Significatif |

#### Recommandations prioritaires :
- Sexe (DI=0.358) et Race (DI=0.347) sont les axes majeurs de discrimination indirecte.
- Intersectionnalité : femmes de certaines origines cumulent les désavantages.
- Audit immédiat du processus décisionnel (critères promotion, évaluation).
- Education non problématique : corrélation revenus-éducation est structurelle.

## 3. Processus de collecte

> Origine UCI Adult Census 1994 + enrichissement Athéna RH 2026.

- **Données UCI** : Census 1994, 32 561 individus, 14 features d'origine.
- **Enrichissement** : Colonne `manager_comments` synthétisée pour phase d'anonymisation asynchrone (contient PII simulées).
- **Pas de nettoyage destructif** : données conservées telles quelles sauf agrégation `native_country` → `native_us`.

## 4. Preprocessing appliqué

> Ce que **votre binôme** a fait dans la phase sync.

- **Agrégation** : `native_country` (40+ modalités) → `native_us` (binaire) pour stabilité variance.
- **Pas d'imputation** : valeurs manquantes conservées (workclass/occupation ~5.6%, native_country ~1.8%).
- **Validation qualité** : Vérification cohérence education ↔ education_num, absence d'outliers pathologiques.
- **À faire phase async** : Anonymisation des textes libres `manager_comments` (détection + masquage PII).

## 5. Usages prévus / à éviter

**Usages prévus** :
- Audit éthique interne (détection biais sexe/race dans rémunération).
- Entraînement modèle IA supervisé (regression/classification revenus) **avec avertissement explicit** : risque amplification biais.
- Recherche académique avec embargo confidentialité (anonymisation préalable).

**Usages à éviter** :
- 🚫 Scoring recrutement ou décisions RH automatisées **sans révision humaine**.
- 🚫 Publication directe données personnelles (PII en `manager_comments`).
- 🚫 Entraînement modèle sans repondération ou stratification par sex/race.

## 6. Distribution

- **Destinataire** : Athéna RH (Laurence Béthencourt, DPO)
- **Format** : CSV (sync phase) → Parquet snappy (async phase après anonymisation)
- **Conditions** : Confidentialité stricte. Accès limité audit interne + DSI (données PII). Destruction après 6 mois post-anonymisation.

## 7. Maintenance

- **Mainteneur·euses** : Julien C, Théo
- **Version** : 1.0.0 — 17/06/2026
- **Signaler un problème** : 

---

*Datasheet produite en binôme dans le cadre du brief M2-B2 ATOS.*