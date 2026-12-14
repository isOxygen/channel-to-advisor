# Release notes

## v1.0.0

First packaged release of the four advisor examples and the pipeline used to build them.

- Explore social media, sales, entrepreneurship and management through 815 analyzed videos. The source inventories include two additional videos excluded for transcript quality.
- Reproduce a 94× reach comparison offline and follow its timestamp back to the video.
- Preserve number-only captions, discard cue identifiers and avoid truncating numbers when consecutive captions share a prefix.
- Run 110 calculator examples and three caption regression tests with `bash tests/check.sh`. GitHub Actions runs the same command on pushes and pull requests.

### Limitations

The included advisor notes are in Brazilian Portuguese. The downloader and transcript builder currently select English captions. Building a new advisor also needs manual synthesis and review. Raw transcripts and per-video notes are excluded, so the offline checks cannot validate every source citation.
