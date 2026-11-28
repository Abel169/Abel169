# Références motion design · Prompt Motion

`index-prompt-motion.json` recense les 239 vidéos de la galerie https://prompt-motion.com (relevé du 28/11/2026) : titre, catégories de style, lien de la page et lien de la vidéo.

## Méthode, à chaque nouvelle vidéo
1. Définir le sujet et l'objectif (pub, tuto, conseil, histoire de marque…).
2. Chercher dans l'index 2 ou 3 références dont les catégories correspondent : Product UI, Kinetic type, Photos, Characters, Charts, Diagrams, Shapes, Particles, Phone, Code, Music.
3. Télécharger leurs vidéos, faire une planche d'images, et analyser le rythme, les transitions, la typographie et la palette.
4. **S'inspirer des techniques, ne jamais copier** : les vidéos et les prompts appartiennent à leurs créateurs. On adapte au contexte malien et à la marque du client.
5. Indiquer en une ligne à Abel quelles références ont inspiré la vidéo.

Les sites `prompt-motion.com` et `media.prompt-motion.com` sont autorisés dans l'environnement réseau.

---

# Motion Prompt · bibliothèque de mouvements (MIT)

`motion-prompt/` est une copie locale de https://github.com/showheyohtaki/motion-prompt (licence MIT, © 2026 Shohei Ohtaki) : **264 mouvements nommés et numérotés** (#001 à #264), avec pour chacun le timing, l'easing et le code Canvas 2D. Ils sont rangés en 11 packs : motion, motion2, camera, camera2, ui, lp, lp2, lp3, photo, artstyle, diagram.

Utilisation hors ligne :
```sh
export MOTION_PROMPT_BASE=$PWD/references-motion/motion-prompt/api/v1
S=references-motion/motion-prompt/skills/motion-prompt/scripts/motion-prompt.mjs
node $S search logo reveal            # trouver un mouvement pour une scène
node $S get 17 5                      # spec + code des mouvements choisis
node $S kit motion                    # constantes et fonctions du pack
```
Galerie animée : https://showheyohtaki.github.io/motion-prompt/

Règles :
- Reprendre les timings et les easings tels quels. On ne change que le texte, les couleurs et les images.
- Garder la ligne `// Motion Prompt #ID · MIT License …` dans le code porté (attribution exigée par la licence).
- Dans chaque compte rendu à Abel, citer les numéros utilisés (ex. « #017 Mask transition »).
