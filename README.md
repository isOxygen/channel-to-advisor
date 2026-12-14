# channel-to-advisor

Turn a YouTube channel into an AI advisor you can audit.

I run a few small businesses (an electronic music collective with 20k+ attendees, marketing consulting, and I help run an online English school) and I wanted advice from people like Gary Vaynerchuk applied to *my* numbers, not generic summaries. LLM summaries of a channel are confident and unverifiable. So I built a pipeline where every rule the advisor uses points to the exact video and minute it came from, and a script checks that it's really there.

I've run it on four channels so far (815 videos, ~430 hours). All four advisors are in this repo:

| Advisor | Channel | Videos | Lines of reasoning | Calculator test |
|---|---|---|---|---|
| Social media | [Gary Vaynerchuk](https://www.youtube.com/@garyvee) (EN) | 192 | 20 | 43/43 |
| Sales | [Alfredo Soares](https://www.youtube.com/@alfredosoares) (PT) | 120 | 20 | 22/22 |
| Entrepreneurship | [Bruno Faggion](https://www.youtube.com/@bruno_faggion) (PT) | 336 | 22 | 24/24 |
| Management | [Bruno Nardon](https://www.youtube.com/@bruno.nardon) (PT) | 167 | 19 | 21/21 |

"Calculator test" = how many of the author's own on-video calculations the advisor's calculator reproduces.

## How it works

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
  │  check every cited minute exists in that transcript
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

Transcripts and per-video notes aren't included (they're derived from someone else's content). `pipeline/baixar.sh` rebuilds them from the public channel.

The prompts and the doctrine are in Brazilian Portuguese, because that's the language I work in. The pipeline itself is language-agnostic.

## Try it offline

From the repository root, run the caption tests and all four advisor calculators with Python 3. No API keys or downloads are needed.

```bash
bash tests/check.sh
```

The calculators compare results against 110 built-in examples. These checks do not verify the original videos. If you find a discrepancy, open an issue with the advisor name, video timestamp, inputs, expected result and actual output. For caption bugs, include a short synthetic VTT sample.

## Run it on another channel

```bash
mkdir -p mychannel/_build && cd mychannel/_build
yt-dlp --flat-playlist --print "%(id)s\t%(duration)s\t%(view_count)s\t%(title)s" \
  https://www.youtube.com/@CHANNEL/videos > lista-videos.tsv
bash ../../pipeline/baixar.sh 1 200            # PROXY=... if YouTube blocks your IP
# put the ids you want in janela.txt, then:
python3 -I ../../pipeline/montar.py
# split transcripts into batches, run one agent per batch with prompt-fichador.md
python3 -I ../../pipeline/conferir_fichas.py ..
python3 -I ../../pipeline/digest.py            # from mychannel/
# synthesis agents per slice with roteiro-sintese.md, then edit MAP in consolidar.py
python3 -I ../../pipeline/consolidar.py
python3 -I ../../pipeline/conferir_doutrina.py ../doctrine.md
```

Built by Yuri Pontes ([@ybrydmusic](https://x.com/ybrydmusic)).
