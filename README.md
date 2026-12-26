# Look, Listen & Spell

A drag-and-drop spelling game for young children, built on the Kiddymaitri 300-word list.

A picture is shown and the word is spoken. The child drags scrambled letter tiles into the empty boxes. A correct word gets confetti, stars, praise and the word spoken again. A wrong arrangement marks the misplaced letters in red, sends them back to the tray, and the child tries again.

## Run it

Open `index.html` in a browser. There is no build step and no server is needed.

## How to play

- **Drag** a letter into a box, or **tap** a letter to drop it into the next empty box.
- Tap a letter that is already in a box to send it back to the tray. Dragging it onto another box swaps the two letters.
- The yellow speaker button replays the word.
- **Hint** puts the next correct letter in place. **Start over** clears the boxes. **Skip** moves on.
- With a keyboard, type a letter to place it, press Backspace to undo, and press Enter for the next word.
- Stars per word: 3 for no mistakes and no hints, 2 for up to two mistakes or hints, otherwise 1. Progress is saved in the browser.

## Words

All 300 words, in 4 levels and 5 groups (Animals, Birds, Vegetables, Fruits, Flowers), use the IDs from the word list: `LS001` to `LS300`. For two-word names such as "Polar Bear", the boxes keep a gap between the words, and only the letters get tiles.

## Pictures and sound: use your own files

The game looks for your own files by word ID first:

| What | Put it here | Example |
|---|---|---|
| Picture | `assets/images/LS###.png` (or `.jpg`, `.webp`) | `assets/images/LS002.png` for Cat |
| Pronunciation | `assets/audio/LS###.mp3` | `assets/audio/LS002.mp3` |

If there is no file for a word:

- **Picture:** the built-in picture is used. That is an emoji for about half the words, and a photo from Wikimedia Commons (`assets/photos/`) for the rest. The photo's author and licence are shown on the picture, as the licences require. They are also listed in `assets/photos/credits.json`.
- **Sound:** the browser's own voice reads the word. It prefers an Indian English voice, then British, then any English voice. Voice quality depends on the device, so recorded audio is recommended for production.

## Illustrations

Generated picture-book illustrations live in `assets/art/LS###.jpg`. When a word has one, it is shown in place of the photo or emoji. The exact prompt for every word is in `tools/art_prompts.py`, so the remaining words can be generated in the same style. To list all the prompts, run `python3 tools/art_prompts.py`. To add a generated image, run `python3 tools/save_art.py LS008=/path/to/image.png`, then `python3 tools/fetch_images.py --only-js`.

## Changing the word list

Edit `tools/word_data.py`, then run:

```
python3 tools/fetch_images.py
```

This fetches photos for any new words without an emoji and regenerates `words.js`. To rebuild `words.js` only, run `python3 tools/fetch_images.py --only-js`.

## Files

- `index.html`, `style.css`, `game.js`: the game
- `words.js`: generated word data
- `assets/photos/`: downloaded photos and their credits
- `assets/images/`, `assets/audio/`: your own artwork and recordings (optional)
- `tools/`: the word list source and the photo fetcher
