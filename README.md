# FFIX Jump Rope — Xbox Cloud Gaming (Windows)

[Français](#français) | [English](#english)

A Python script that sends Xbox **A** button presses through a virtual Xbox 360 controller to help automate Vivi's jump-rope challenge in **Final Fantasy IX**, including when playing on PC via **Xbox Cloud Gaming**.

**Verified result:** 1,001 consecutive jumps and the corresponding Xbox achievement unlocked by the project tester on **15 December 2026**. This is a report of one successful run, **not** a guarantee for other cloud sessions or machines.

## Français

### Installation

1. Sur Windows, installez Python 3 (avec le lanceur `py`).
2. Téléchargez `FFIX_V1_2.py` et `Lancer_FFIX_V1_2.bat` dans le même dossier.
3. Installez la dépendance dans un terminal :
   ```powershell
   py -m pip install vgamepad
   ```
   L'installation de `vgamepad` peut demander l'installation du pilote de manette virtuelle **ViGEmBus**.
4. Fermez reWASD ou désactivez ses remappages pour éviter les manettes virtuelles en doublon.
5. Vérifiez que le jeu reçoit bien les commandes de la manette Xbox 360 virtuelle.

### Utilisation

1. Lancez Final Fantasy IX sur Xbox Cloud Gaming, sur PC.
2. Placez Vivi au défi de la corde à sauter, au compteur **« 0 fois »**, prêt à commencer.
3. Double-cliquez sur `Lancer_FFIX_V1_2.bat` et appuyez sur **Entrée** dans la fenêtre.
4. Revenez dans le jeu pendant le compte à rebours de **5 secondes**.
5. Le script envoie automatiquement les pressions de **A** ; il s'arrête après **1 001 pressions**. Utilisez **Ctrl+C** dans le terminal pour l'interrompre.

### Réglages / limitations

Dans `FFIX_V1_2.py` :
- `PRESS_DURATION_MS = 80` : durée de maintien de A (réglage ayant permis la réussite de la tentative rapportée).
- `FIRST_JUMP_DELAY_MS = 890` : temporisation de départ.
- `START_COUNTDOWN_SECONDS = 5` : délai pour revenir dans le jeu.
- `TOTAL_JUMPS = 1001` : nombre de pressions envoyées.

Les intervalles varient en fonction du palier de sauts. La transmission des entrées en streaming peut être affectée par la latence et la gigue réseau. La réussite n'est **pas garantie**. Le compteur affiché par le script est celui des *pressions envoyées*, pas une lecture du compteur réel du jeu.

### Crédits

- **Projet et essais en jeu :** Clayze829 (GitHub : [Clayze829](https://github.com/Clayze829)).
- **Développement du script Python et adaptation à la manette Xbox virtuelle :** **ChatGPT (OpenAI)**, au cours d'une session collaborative avec Clayze829.
- **Référence technique pour les temporisations :** [car1bo/FFIXJumpRope](https://github.com/car1bo/FFIXJumpRope), par **Carl Bonner**, distribué sous licence MIT. Le projet original utilise PowerShell et des entrées clavier ; cette adaptation utilise Python et `vgamepad`.

Ce dépôt est un projet communautaire non officiel, sans affiliation avec Square Enix, Microsoft, Xbox ou OpenAI.

## English

### Setup

1. Install Python 3 for Windows (including the `py` launcher).
2. Put `FFIX_V1_2.py` and `Lancer_FFIX_V1_2.bat` together in the same folder.
3. Run `py -m pip install vgamepad`. The package may require the **ViGEmBus** virtual controller driver.
4. Disable other controller-remapping tools such as reWASD while using this script.
5. Confirm the game recognizes the virtual Xbox 360 controller.

### Running

1. Start Final Fantasy IX through Xbox Cloud Gaming on your Windows PC.
2. Stand at the jump-rope minigame with the displayed count at **0**.
3. Launch `Lancer_FFIX_V1_2.bat`, then press **Enter**.
4. Focus the game during the **five-second countdown**.
5. The script sends Xbox **A** presses. Press **Ctrl+C** in its command window to stop.

The reported successful run used **80 ms** button presses and reached **1,001 jumps**. The script does not read the game's jump counter, and cloud input latency may vary: results are not guaranteed.

**Credits:** Project ownership and real-game testing: Clayze829 / [Clayze829](https://github.com/Clayze829). Python script and virtual Xbox controller adaptation: **ChatGPT (OpenAI)**. Timing inspiration and original PowerShell project: **Carl Bonner** / [car1bo/FFIXJumpRope](https://github.com/car1bo/FFIXJumpRope) (MIT License).

**License:** MIT. See [`LICENSE`](LICENSE) for attribution and full terms.
