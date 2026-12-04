# Toples Suara — Cerita Pendek Terbaik untuk Animasi AI

[![make.fun](https://make.fun/badge/u-coral-stork-91-cerita-pendek-terbaik-untuk-animasi-6ad78ce6.svg)](https://make.fun/bounty/u-coral-stork-91-cerita-pendek-terbaik-untuk-animasi-6ad78ce6)
[![rank](https://make.fun/badge/u-coral-stork-91-cerita-pendek-terbaik-untuk-animasi-6ad78ce6/Hasanrdp/u-coral-stork-91-cerita-pendek-terbaik-untuk-animasi-6ad78ce6/rank.svg)](https://make.fun/bounty/u-coral-stork-91-cerita-pendek-terbaik-untuk-animasi-6ad78ce6)
[![reward](https://make.fun/badge/u-coral-stork-91-cerita-pendek-terbaik-untuk-animasi-6ad78ce6/Hasanrdp/u-coral-stork-91-cerita-pendek-terbaik-untuk-animasi-6ad78ce6/reward.svg)](https://make.fun/bounty/u-coral-stork-91-cerita-pendek-terbaik-untuk-animasi-6ad78ce6)

Entry for the [make.fun bounty "Cerita Pendek Terbaik untuk Animasi AI"](https://make.fun/bounty/u-coral-stork-91-cerita-pendek-terbaik-untuk-animasi-6ad78ce6): one short story, at most 1000 characters, written to be turned into an AI animation.

## The story

Every morning before school, Dimas climbs to the roof carrying a dozen glass jars. He catches the sound of rain on zinc, the ice-cream cart's bell, the call to prayer from the mosque at the end of the street — and his grandmother's laugh. Grandma has been deaf since she was small; in her whole life she has never heard her own laugh.

On Grandma's seventieth birthday, Dimas opens his jars one by one in the quiet room. Rain. Bell. Call to prayer. Grandma hears nothing, but she smiles every time.

The last jar is labelled "Grandma's Voice". Dimas opens it. Grandma blinks — then laughs, loud and long, because for the first time in her life, she hears her own laugh. Dimas laughs along, crying.

The city finally got in. Not through the ears, but through a laugh returning to its owner.

## How it runs

`main.py` (Python 3, standard library only) writes the story to `/output/entry.txt` and verifies it first against a pinned SHA-256 and exact byte count, so a changed story fails loudly instead of submitting the wrong text.

```sh
python3 main.py            # writes /output/entry.txt
OUTPUT_DIR=/tmp/out python3 main.py   # local trial
```

Output: 838 characters, 840 bytes, UTF-8, deterministic across runs.

## License

MIT — see [LICENSE](LICENSE).
