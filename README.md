# File integrity monitor

Which files changed since the last trusted snapshot?

![Cumulative changes from the actual temporary folder demo. The final scan reports one modification, one deletion and one addition.](preview.jpg)

Cumulative changes from the actual temporary folder demo. The final scan reports one modification, one deletion and one addition. [Reproduce the plot](plot.py) with Matplotlib and NumPy using `python plot.py`.

The demo edits one file, adds one and removes one in a temporary folder. An unchanged fourth file generates no event.

### Experiment

**Content matching.** Pair deleted and added paths only when their digest occurs once on each side of the change. Ambiguous copies remain separate events. The demo works in a temporary directory. A matching digest suggests a move but cannot prove intent. Run `python study.py` to reproduce [the recorded output](study.csv).

### Example output

~~~text
deleted    old.txt
modified   policy.ini
added      report.csv
~~~

### How it works

Stream each regular file through SHA-256. Compare relative paths and digests against a JSON baseline stored outside the monitored directory. Each run prints events and exits with status 1 on changes.

### Run locally

Use Python 3.12 in a fresh virtual environment.

~~~sh
python main.py
python -m unittest -v
~~~

Create a baseline with `python main.py ./sample --baseline ../baseline.json --init`. Repeat without `--init` to check. Redirect stdout to an external JSONL log.

### Verification and limits

The [test suite](test_main.py) passed 5 checks locally. The [example](example.txt) comes from [main.py](main.py) with its default inputs.

Local snapshots cannot detect tampering with the baseline itself. Protect that file separately. Symlinks are skipped. Use a quiet directory to avoid partial writes.

_New study project · AI-assisted implementation._
