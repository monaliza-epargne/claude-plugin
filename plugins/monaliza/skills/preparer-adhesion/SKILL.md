---
name: preparer-adhesion
description: Préparer, compléter ou reprendre une demande d'adhésion au PER Monaliza pour un client du conseiller (brouillon, formulaire, versements programmés, choix des fonds). À utiliser dès que le conseiller parle d'adhésion, de souscription PER, de brouillon de dossier ou d'un client à faire adhérer.
---

# Préparer une demande d'adhésion Monaliza

Le connecteur Monaliza donne ses règles à la connexion : suis-les en priorité.

1. Vérifie qui est connecté avec `whoami` (conseiller, cabinet, droits).
2. Cherche un brouillon existant pour ce client (`list_subscription_drafts`) avant d'en créer un ; reprends-le s'il existe (`get_subscription_draft`).
3. Sinon crée le brouillon (`create_subscription_draft`), puis complète-le (`update_subscription_form`, `update_subscription_programming`, `list_funds` pour les fonds).
4. Pose les questions manquantes une par une ; n'invente rien.
5. Avant `validate_subscription_form`, résume le dossier et attends un « oui » explicite du conseiller.
6. Termine par le lien du dossier : le conseiller dépose les pièces et signe dans l'app.

Si le connecteur n'est pas connecté, explique au conseiller comment le connecter : onglet Connecteurs du plugin Monaliza dans Claude, ou `/mcp` dans Claude Code.
