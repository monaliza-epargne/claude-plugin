# Plugin Monaliza pour Claude

Ce plugin connecte Claude à Monaliza pour préparer et reprendre des demandes d'adhésion au PER en discutant. Claude crée le brouillon, complète le formulaire et les versements programmés, puis vous donne le lien du dossier : vous déposez les pièces et signez dans l'app Monaliza. Quand vous le lui demandez, Claude peut aussi valider le formulaire : cela lance le contrôle PPE / sanctions et ouvre le dossier chez l'assureur. Il ne peut ni charger de pièces ni envoyer un dossier en signature.

## Installer

**Claude (web et Desktop)** : Personnaliser › Plugins › Ajouter › Ajouter une marketplace, collez `monaliza-epargne/claude-plugin`, ajoutez le plugin **Monaliza**, puis dans son onglet Connecteurs cliquez sur **Connecter** et autorisez l'accès sur Monaliza.

**Claude Code** :

```
/plugin marketplace add monaliza-epargne/claude-plugin
/plugin install monaliza@monaliza
```

puis `/mcp` › monaliza › s'authentifier.

## Recette (équipe Monaliza)

Les branches `develop` et `release` du dépôt portent le même plugin, branché sur les environnements de développement et de recette (comptes et données de test). Dans Claude Code :

```
/plugin marketplace add monaliza-epargne/claude-plugin#develop
/plugin install monaliza-dev@monaliza-dev
```

ou `#release` puis `monaliza-uat@monaliza-uat`. Claude (web) lit seulement la branche principale.

## Contenu

- un connecteur MCP vers `https://api.monaliza.fr/mcp` (connexion OAuth, aucun secret dans ce dépôt) ;
- une compétence « Préparer une demande d'adhésion ».

L'accès se révoque à tout moment dans Monaliza, Profil › Applications connectées.
