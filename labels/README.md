# labels: index of the benchmark

| File | Content |
|---|---|
| `labels.jsonl` | one line per labelled netlist (5,244): sample, flow, circuit, population, tier, grade and the folder of its `label.json` |
| `hosts.json` | the 46 circuits: family, ports, clock and reset, upstream source and licence |
| `flows.json` | the three synthesis flows: tools, versions and script hashes |
| `MANIFEST.json` | every file under `circuits/` and `labels/` with its size and SHA-256 |

The `path` in `labels.jsonl` is relative to the repository root, for example
`circuits/s27/synthesis/trojan_inserted/lt4_contra_bit/ll_classic@3.1.0.dev3`.

Read the index in Python:

```python
import json
labels = [json.loads(line) for line in open("labels/labels.jsonl")]
functional = [x for x in labels if x["tier"] == "functional"]
```
