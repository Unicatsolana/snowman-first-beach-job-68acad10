# Local test results

Run from the repository root, 2026-12-16.

```sh
python3 main.py out1
python3 main.py out2
cmp out1/entry.png out2/entry.png
cmp out1/entry.png entry.png
```

Output:

```
wrote out1/entry.png (398640 bytes)
wrote out2/entry.png (398640 bytes)
BYTE-IDENTICAL
```

Checks on `entry.png` and both outputs, all three identical:

- Size: 398,640 bytes, under the 1,048,576 byte (1 MiB) gate
- Dimensions: 1024x1024, read from the PNG IHDR chunk
- PNG signature: valid
- sha256 prefix: 4cc365ad2f130ecf, same for the shipped file and both runs

`main.py` itself re-checks the signature, size gate and dimensions on
every run and exits nonzero if any of them fail. No absolute local
paths appear in any shipped file.
