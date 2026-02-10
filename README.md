# Title Generator

Generate intriguing, authentic article titles from rough ideas or full drafts.

## Prerequisites

- Python 3.6+

## Usage

```bash
# From a short idea
echo "How to use Git rebase effectively" | ./scripts/run.sh

# Generate 10 titles
echo "The future of remote work" | ./scripts/run.sh --count 10

# Professional tone
echo "Machine learning in healthcare" | ./scripts/run.sh --style professional

# JSON output
echo "Building APIs with Go" | ./scripts/run.sh --format json

# From a longer draft
cat article-draft.md | ./scripts/run.sh --count 8 --style mixed
```
