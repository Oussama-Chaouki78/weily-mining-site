# Site Weily Mining (hors GoDaddy)

Site statique en 7 langues (fr, en, zh-tw, zh-cn, ru, hi, ar), une adresse par langue : `/fr/`, `/en/`, etc.

## Contenu du dossier
- `dist/` : généré par le build (non versionné)
- `content.py`, `ar.py` : tous les textes (fr et en = textes d'origine du site)
- `build_site.py` : régénère `dist/` après une modification de texte
- `site_assets/` : feuille de style et script
- `fetch_images.sh` : copie les photos depuis GoDaddy
- `build.py`, `out/` : les blocs HTML utilisés dans GoDaddy (version actuelle)

## Fonctionnement
- Chaque push sur `main` lance le workflow GitHub Actions : redimensionnement des photos, génération des pages, déploiement sur GitHub Pages.
- Les photos sont dans `images/` (copiées une fois depuis l'ancien site). Pour en ajouter ou en remplacer, déposer le fichier dans `images/`.
- `site.env` : `WM_BASE` (`/weily-mining-site` tant que le site est servi sous github.io, vide une fois sur weilymining.com) et `WM_SITE_URL`.
- Le formulaire envoie via FormSubmit vers l'adresse définie dans `FORM_ENDPOINT` (`build_site.py`). La première soumission déclenche un mail d'activation à cette adresse.

## Bascule du domaine (le jour J)
1. Dans `site.env` : vider `WM_BASE`, mettre `WM_SITE_URL` à `https://weilymining.com`, pousser, puis ajouter le domaine dans Settings > Pages.
2. Chez GoDaddy (DNS) : enregistrements A de `@` vers 185.199.108.153, 185.199.109.153, 185.199.110.153, 185.199.111.153, et CNAME `www` vers `oussama-chaouki78.github.io`.
3. Vérifier le site et le formulaire sur weilymining.com, puis seulement ensuite résilier l'abonnement Websites + Marketing (garder le domaine).

Dépendance du build : `pip install opencc-python-reimplemented`
