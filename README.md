# promptdiff

Two system prompts, and the only change is one line. promptdiff prints that delta. A line that differs only by whitespace is not a change.

```
python promptdiff.py old.txt new.txt
```

`new.txt` added one line.

```
+ Cite the file.
```

Removed lines start with `- `. There is no network call.

```
python -m unittest test_promptdiff.py
```

Standard library only.

What is not built yet is in [ROADMAP.md](ROADMAP.md): a word diff inside a changed line.
