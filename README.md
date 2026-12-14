# channel-to-advisor

Turn a YouTube channel into an AI advisor you can audit.

## Try a real example

A B2B account averages 500 views per post. One post gets 47,000. How far above baseline was it?

Run this from the repository root with Python 3. No API key, downloads or model required.

```bash
python3 -I example-garyvee/skill/contas.py sobre_indexacao --views_peca 47000 --media_conta 500
```

The result is **94.0**, or 94 times the account average. Change either number to compare your own post. The ratio measures reach and says nothing about sales.

Trace the calculation from [the Python function](example-garyvee/skill/contas.py) to [rule K3](example-garyvee/doctrine.md#L420) and [the cited video at 25:32](https://youtu.be/78C3TNRbVyY?t=1532). The rule leaves the threshold for promotion open.

## Four worked examples

I wanted advice I could apply to my own businesses and check against the original speaker. Each example includes a video inventory, cited reasoning, an agent skill and a calculator.

The four inventories cover 817 videos (about 429 hours). I analyzed **815** after excluding [two recordings with unusable transcripts](example-bruno-nardon/doctrine.md). The table counts analyzed videos.

| Advisor | Channel | Videos | Lines of reasoning | Calculator test |
|---|---|---|---|---|
| Social media | [Gary Vaynerchuk](https://www.youtube.com/@garyvee) (EN) | 192 | 20 | 43/43 |
| Sales | [Alfredo Soares](https://www.youtube.com/@alfredosoares) (PT) | 120 | 20 | 22/22 |
| Entrepreneurship | [Bruno Faggion](https://www.youtube.com/@bruno_faggion) (PT) | 336 | 22 | 24/24 |
| Management | [Bruno Nardon](https://www.youtube.com/@bruno.nardon) (PT) | 167 | 19 | 21/21 |

"Calculator test" = built-in arithmetic checks passed, including cases where a speaker's estimate differs from the calculated result.

[Contribute](CONTRIBUTING.md) · [Report a security issue](SECURITY.md) · [Release notes](CHANGELOG.md)

## How it works (Gary Vaynerchuk example)

```
YouTube channel
  │  yt-dlp: list every video, download auto-captions
  ▼
transcripts with [mm:ss] stamps every ~30s          vtt2txt.py, montar.py
  │  parallel agents, one batch each, fixed template
  ▼
one structured note per video                        prompt-fichador.md, fichamento-template.md
  (question it answers, step-by-step reasoning,
   rules, numbers, caveats, sales pitch, speaker:
   [A] author vs [C: name] guest, every item [mm:ss])
  │  flag missing timestamps and suspiciously late citations
  ▼                                                  conferir_fichas.py
doctrine index → 4 chronological slices → synthesis  digest.py, roteiro-sintese.md
  │  only reasoning repeated in 2+ videos becomes a "line";
  │  guest opinions and dated platform tactics kept apart
  ▼
merge slices, count distinct supporting videos       consolidar.py
  ▼
doctrine.md: 20 lines (S00-S19) with video counts,   conferir_doutrina.py checks every
formulas, contradictions over time, author bias,     `id [mm:ss]` citation against the notes
what doesn't transfer to a 1-5 person business
  ▼
SKILL.md (agent procedure) + contas.py (calculator)  contas.py teste: 43/43 of his own
                                                      worked examples reproduce
  ▼
blind back-test: an isolated agent session gets only the skill and
past decisions of mine written down *before* reading the channel,
with outcomes sealed. It predicts, then I compare.
```

## Design choices that matter

- **Citations or it didn't happen.** Every claim in the doctrine carries `videoId [mm:ss]`. `conferir_doutrina.py` fails the build if any citation isn't in the per-video note, and `conferir_fichas.py` flags notes citing minutes past the end of the video (a sign that an agent mixed up files).
- **Author vs guest.** Podcasts and Q&As mix voices. Only the author's reasoning counts as evidence. Guest reasoning goes to a separate section that says whether he agreed or pushed back.
- **Count, don't vibe.** A line's weight is the number of distinct videos supporting it (S00 "the piece decides reach, not the follower count": 68 videos).
- **Bias is data.** Each note records what he was selling in that video. The doctrine flags lines that line up with his products (live shopping, collectibles, agency services).
- **Scale translation.** He talks from an agency of thousands posting 400 pieces a day. Every line has a "minimum version for 1-5 people", and a "what doesn't transfer" section keeps only the question behind his machinery.
- **His math, checked.** The calculator reproduces his on-video arithmetic. Where his numbers don't add up (3 cases), it does the correct math and the test shows the gap.
- **Platform tactics expire.** Anything about a specific platform or algorithm is dated and kept apart from the principles.

## Layout

```
pipeline/            scripts and agent prompts (generic, run per channel)
example-garyvee/
  doctrine.md        the distilled method, fully cited (Portuguese)
  inventario.tsv     the 192 videos: date, id, duration, views, title
  consolidado-ids.json  which videos support each line
  skill/SKILL.md     agent skill that applies the doctrine to a real decision
  skill/contas.py    calculator, `python3 contas.py teste`
example-alfredo-soares/   same structure (sales)
example-bruno-faggion/    same structure (entrepreneurship)
example-bruno-nardon/     same structure (management)
```

The four skills know about each other: a question with a sales half and a management half gets split, and each advisor says which part belongs to the other.

Transcripts and per-video notes aren't included (they're derived from someone else's content). The downloader fetches captions. Generating the notes requires a separate agent step.

The prompts and the doctrine are in Brazilian Portuguese, because that's the language I work in. The pipeline itself is language-agnostic.

## Try it offline

From the repository root, run the caption tests and all four advisor calculators with Python 3. No API keys or downloads are needed.

```bash
bash tests/check.sh
```

The calculators compare results against 110 built-in examples. These checks do not verify the original videos. If you find a discrepancy, open an issue with the advisor name, video timestamp, inputs, expected result and actual output. For caption bugs, include a short synthetic VTT sample.

## Run it on another channel

Start with a public channel whose captions you have permission to process. This walkthrough uses English captions. Install yt-dlp, Node.js, Bash, Python 3 and GNU timeout. Start from the repository root in a fresh workspace. Replace CHANNEL with the channel handle and try three videos first.

```bash
mkdir -p mychannel/_build/subs mychannel/fichamentos
cp pipeline/* mychannel/_build/
cd mychannel/_build
yt-dlp --flat-playlist --playlist-end 3 --print $'%(id)s\t%(duration)s\t%(view_count)s\t%(title)s' \
  https://www.youtube.com/@CHANNEL/videos > lista-videos.tsv
cut -f1 lista-videos.tsv > janela.txt
bash baixar.sh 1 3
python3 -I montar.py
```

Check the transcript count and inspect any missing captions before continuing. For each transcript in `../transcricoes/`, use [the note prompt](pipeline/prompt-fichador.md) and [template](pipeline/fichamento-template.md) to write `../fichamentos/<video-id>.md`. Review the notes, then run these commands from the same build directory.

```bash
python3 -I conferir_fichas.py ..
(cd .. && python3 -I _build/digest.py)
```

Review suspicious notes before synthesis. Follow [the synthesis guide](pipeline/roteiro-sintese.md) to produce four slice files in the build directory. Adapt the example-specific MAP in your copy of `consolidar.py` and run `python3 -I consolidar.py`. Write the reviewed synthesis to `../doctrine.md` and run `python3 -I conferir_doutrina.py ../doctrine.md`. Check that the reported citation count is nonzero. A timestamp match tells you where to look. Read the source to assess the claim.

Built by Yuri Pontes ([@ybrydmusic](https://x.com/ybrydmusic)).
