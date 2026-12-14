# Contributing

Start with a [good first issue](https://github.com/yuri-pontes/channel-to-advisor/labels/good%20first%20issue) or describe a reproducible problem. English and Brazilian Portuguese are both welcome. For sensitive reports, follow [SECURITY.md](SECURITY.md).

## Run the checks

Fork the repository, clone your fork and use a topic branch. From the repository root, with Bash and Python 3.10 or later, run

```bash
git switch -c fix/caption-example
bash tests/check.sh
```

No network, API keys or additional packages are needed for the tests. To isolate a caption failure, run

```bash
python3 -B -m unittest discover -s tests -p test_captions.py -v
```

## What makes a useful change

- **Captions** — Add a short, invented VTT cue with expected text and timestamp in `tests/test_captions.py`. Check that it fails before the fix and passes afterwards.
- **Calculators** — Include the exact command, inputs with units, expected arithmetic and actual output. Add a case to the relevant calculator's `teste()` or a separate regression test.
- **Evidence** — Cite a public video ID and timestamp. Distinguish the speaker from a guest and label any estimates. Keep full transcripts, private notes and credentials out of the patch.

Open a focused pull request against main. Describe what changed, link the issue and include the checks you ran. Mention any pipeline stages you could not test. Review the diff for generated files before submitting.
