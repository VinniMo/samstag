# Réorganisation R5 — application web — 16 novembre 2026

La factory sans effet de bord vit dans `samstag/web/app.py`, les routes et leurs
services bornés dans `samstag/web/routes.py`, le formulaire dans
`samstag/web/feedback.py` et l'instance Gunicorn dans `samstag/web/wsgi.py`.
Les anciens imports `app` et `feedback` restent compatibles jusqu'à R6.

Le template, les styles, le JavaScript, le logo et les polices vivent sous
`samstag/templates/` et `samstag/static/`. Flask reçoit ces chemins absolus à
partir du paquet ; tous les fichiers déplacés sont identiques octet par octet à
la référence, notamment le logo et les polices contrôlés par SHA-256.

Les 15 fonctions web communes et les trois fonctions de retour ont des corps
AST identiques à la référence. L'import de `samstag.web.app` dans un processus
neuf ne crée aucune base.
Trente-six scénarios web ciblés et `make check` réussissent avec 162 tests.
`make report` fonctionne sur la base locale isolée. Les 85 parcours Playwright
passent sur Chromium, Firefox, WebKit et les deux profils mobiles ; routes,
cookies, retours, assets, clavier et mise en page sont couverts.

Aucune collecte distante, base réelle, interface de production, VPS ou Render
n'est modifié. Suite : R6, adoption des nouveaux chemins et retrait contrôlé
des relais historiques.
