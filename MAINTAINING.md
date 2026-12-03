# checklist-seo-geo (plugin Claude Code)

Plugin et catalogue (marketplace) à la racine du dépôt : `.claude-plugin/plugin.json` et `.claude-plugin/marketplace.json` (Claude Code, aussi lu par Codex), `.codex-plugin/plugin.json` (Codex, schéma agent-plugins.org), `.cursor-plugin/plugin.json` (Grok Build, ex-Cursor, renommé le 30 novembre 2026 ; le dossier garde son nom). Les trois partagent les skills `skills/audit` et `skills/fix` : garder leur texte neutre (pas de mention propre à Claude) et le même `version` dans les trois manifestes.

Les skills lisent en direct les versions Markdown de https://checklist-seo-geo.com (`/{langue}/checklist.md`, filtres `?modules=` et `?priorities=`, fiches en `.md`) : une modification du contenu des fiches ne demande rien ici.

À mettre à jour quand le site change (code source : dépôt `MG-Digital/seo-geo-checklist`) :

- nombre de tâches (917), de thèmes (49), d'environnements (30), langues publiées (en, fr, es, de) : `plugin.json`, `marketplace.json`, `skills/*/SKILL.md`, `README.md`, `assets/*.svg` ;
- liste des environnements, modules (`local`, `ecommerce`, `saas`, `international`, `migration`, `media`, `community`), priorités (`P0` à `P3`), intitulés de section des fiches, format des lignes de `checklist.md` et de la page Nouveautés (`/{langue}/changelog.md`, `nouveautes.md`…), forme des URL : `skills/*/SKILL.md` ;
- répartition par partie et par priorité : `assets/checklist.svg` ;
- les numéros de tâche cités dans `assets/banner.svg` doivent exister.

Les SVG de `assets/` sont générés par `python3 scripts/make-assets.py` (chiffres en dur dans le script) : modifier le script puis le relancer, garder le style (fond #0b0c0e, accent #c6f432) et vérifier le rendu dans un navigateur.

`assets/social-preview.png` (1280 × 640) est la bannière rendue par Chrome sans interface : c'est l'aperçu du dépôt, à téléverser à la main dans Settings › Social preview de GitHub après chaque changement de la bannière.

Après chaque changement : `claude plugin validate .`, augmenter `version` dans `.claude-plugin/plugin.json`, `.codex-plugin/plugin.json` et `.cursor-plugin/plugin.json` (sinon les utilisateurs ne reçoivent pas la mise à jour), ajouter la version en tête de `CHANGELOG.md`, reporter le même numéro dans la section « Plugin update » des deux `SKILL.md` (deux mentions chacune) et dans `config/services.php` du site (`plugin.version`, annoncée dans l'en-tête des versions Markdown : c'est ce qui prévient les utilisateurs déjà installés, une fois le site déployé), tester avec `claude --plugin-dir .`. Une fois poussé, publier la version sur GitHub avec le texte de sa section du changelog : `gh release create v1.3.0 --target main --title "v1.3.0" --notes "…"` (crée aussi le tag).

Téléchargements : les skills n'autorisent sans confirmation que `skills/*/fetch.sh` (`allowed-tools: Bash(${CLAUDE_SKILL_DIR}/fetch.sh *)`), copie identique dans chaque dossier de skill pour qu'il reste autonome (zip Agensi, copie Cursor). Ne jamais revenir à `Bash(curl *)` : un motif de permission ne contrôle pas les arguments après le `*`, donc il laisse passer n'importe quel hôte ou envoi de données.
