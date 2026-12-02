# Règles de production · Sogoba Créative

Règles fixées le 28 novembre 2026, à appliquer pour chaque vidéo.

## 0. Ligne éditoriale (29 nov.)
- **La priorité, ce sont les vidéos motion design éducatives** : la série « Marques maliennes » (histoires de marques), les conseils et les tutos.
- **Les spots publicitaires se font uniquement sur commande payante** d'un client. On ne fait plus de spots gratuits de démarchage.
- **Toutes les vidéos ont une voix off ElevenLabs**, y compris les spots et les showreels, sauf si Abel demande le contraire.
- **Chaque vidéo terminée est livrée avec** sa **couverture TikTok** (1080×1920, PNG) et sa **description TikTok** (texte, hashtags, heure de publication).

## 1. Ressources gratuites uniquement (mise à jour du 28 nov.)
- **ElevenLabs reste utilisé, en plan gratuit** : **la voix off** est choisie selon le sujet. Pas toujours Tony : David pour les conseils dynamiques, Bakumba pour les histoires de marques, Marco 13 pour les tutos, Dahlia ou Clara pour une voix féminine. Ne pas dépasser le quota gratuit (environ 10 000 crédits par mois).
- **Les effets sonores et la musique : Abel s'en occupe** au montage ou sur TikTok. Livrer la vidéo avec **la voix seule**, bien calée, sans effets ni musique.
- **Les images d'illustration**, de qualité pro et fidèles au texte, dans cet ordre de priorité :
  1. génération d'images ElevenLabs, dans le quota gratuit du jour (environ 3 images) ;
  2. génération d'images Canva, avec les crédits gratuits ;
  3. illustration dessinée en code (SVG/CSS), toujours possible.
  Toujours demander le **format vertical 9:16** au générateur.
- **Les polices** restent gratuites (Fontsource, via npm).
- **Les pubs de clients** respectent les licences : pas de contenu dont la licence interdit l'usage commercial.

## 2. Économiser
- Le moins d'aller-retours possible : vérifier sur quelques images clés, puis faire un seul rendu final.
- Des réponses courtes et utiles.

## 3. « Donne-moi le programme »
Quand Abel demande le programme du jour, livrer directement **une vidéo éducative prête à publier** :
1. un sujet utile pour les commerçants et entrepreneurs maliens (histoire de marque, conseil ou tuto) ;
2. le style qui convient au sujet (voir ci-dessous), jamais le même deux fois de suite ;
3. **une accroche dans la première seconde qui arrête le scroll** : un mouvement inattendu, une question choc, un chiffre ou une contradiction ;
4. la voix off ElevenLabs adaptée, calée mot par mot grâce à la transcription gratuite ;
5. la couverture TikTok, la description, les hashtags et l'heure de publication.

## 4. Références Prompt Motion
Avant chaque vidéo motion design, consulter `references-motion/index-prompt-motion.json`. Choisir 2 ou 3 références du bon style, analyser leurs techniques et les adapter, **sans copier**. Voir `references-motion/README.md`.
Pour **chaque scène**, chercher le mouvement adapté dans **Motion Prompt** (`node … search <mots>`), et le porter avec ses timings exacts. Citer les numéros utilisés à Abel.

## 5. Les styles (planche-styles/)
| Style | Pour quels sujets |
|---|---|
| 1. Papier découpé | Histoires, conseils « humains » |
| 2. Typographie géante | Conseils courts, punchlines |
| 3. Isométrique | Commerce, BTP, logistique |
| 4. Plat et lumineux | Tutos, applis, services |
| 5. Luxe et éditorial | Beauté, mode, haut de gamme |
| 6. Clean & Product UI | Services, applis, banques, voyages, bande démo |

## 6. Les règles qui restent valables
- Ne jamais inventer de faits. Les histoires de marques se font seulement à partir de sources vérifiées.
- Les images de clients et de personnes restent hors de GitHub sans leur accord.
- Aucune dépense publicitaire TikTok sans validation explicite d'Abel.
- La signature SOGOBA CRÉATIVE apparaît sur chaque vidéo. Le lieu de publication est Bamako.

## 7. Histoires de marques maliennes (règles du 29 nov.)
- **57 secondes maximum** pour la voix off. Le script fait environ 750 à 800 caractères.
- **La voix :** ElevenLabs, avec Bakumba, la voix de la série. Kokoro est écarté pour ces vidéos, sa prononciation du français n'étant pas satisfaisante.
- **Une analyse approfondie des informations fournies :** recouper les sources, signaler les contradictions, écarter ce qui n'est pas une source (une réponse de ChatGPT, par exemple), dater les chiffres, puis faire la fiche des faits avant le script.
- Gabarit **Explainer Sogoba** (voir explainer-toguna/ et explainer-tatam/).

## 8. Les courbes de mouvement (easing), d'après l'analyse du 30 nov.
- **Jamais de mouvement linéaire** pour un élément qui entre, sort ou se déplace. Le linéaire n'est permis que pour les défilements continus (braises, lignes de vitesse).
- **Entrée** d'un élément : *ease-out*, il arrive vite et se pose en douceur (quintOut, expoOut), en **0,4 à 0,6 s**.
- **Sortie** : *ease-in*, il démarre doucement puis accélère, et c'est **plus court qu'une entrée** (environ 0,3 s).
- **Déplacement de caméra, traversée d'écran, carrousel** : *ease-in-out*, lent, rapide, lent.
- **Léger dépassement** (overshoot, backOut) : **seulement pour les boutons, les icônes et les tampons**, pas pour les textes ni les grandes images.
- **Le mouvement annonce le texte :** l'élément arrive juste avant ou pendant le mot de la voix, jamais après.

## 9. En attente (à faire seulement quand Abel le demande)
- **Les versions modifiables des histoires de marque**, en deux formes :
  1. un kit « remplir et exporter » (`contenu.txt`, un dossier `photos/`, `exporter.bat`, avec Node.js et FFmpeg sur Windows) pour les épisodes déjà faits ;
  2. un gabarit After Effects 2024 (script `.jsx` avec de vrais calques et images clés), à tester d'abord sur l'épisode 7 (Studio Sam).
- **Rappel :** une nouvelle voix oblige à recaler les temps des scènes.
