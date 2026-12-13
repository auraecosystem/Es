# Developer guide

## 1. Check out the required projects

The Alvin Makefile defaults to a sibling workspace:

```text
workspace/
├── Es/       # this repository
├── es/       # EnglishScript SDK/runtime
└── tmmath/   # math support library
```

The SDK must provide the compiler `es-c`, test runner `es-test`, include files, shared libraries, and runtime data. Install or build a compatible SDK using the instructions published by the EnglishScript project. This repository does not vendor the SDK or establish a pinned SDK version.

## 2. Configure non-default SDK paths

The following Make variables can be passed on the command line or exported through your build environment:

| Variable | Default | Meaning |
| --- | --- | --- |
| `ES_INCLUDE_PATH` | `../es/src/es/include` | SDK headers |
| `ES_LIBRARY_PATH` | `../es/lib` | SDK shared libraries |
| `ES_DATA_PATH` | `../english-script/data` | Runtime data directory |
| `ES_PATH` | `../es/bin` | Directory containing `es-c` and `es-test` |

Example:

```sh
make ES_PATH=/opt/es-sdk/bin \
     ES_INCLUDE_PATH=/opt/es-sdk/include \
     ES_LIBRARY_PATH=/opt/es-sdk/lib \
     ES_DATA_PATH=/opt/es-sdk/share/es all
```

The default data path is a legacy sibling path named `english-script/data`; set `ES_DATA_PATH` explicitly if your SDK installation uses another layout.

## 3. Build

From the repository root:

```sh
make
```

Or build Alvin only:

```sh
make -C src/alvin
```

The build compiles `src/alvin/es/main.es` and its included `.es` modules to `bin/alvin.eso`. The root and `src/Makefile` targets now propagate errors from child builds rather than silently continuing after a failed subdirectory.

## 4. Run tests

Run the complete repository test target:

```sh
make test
```

Run Alvin tests directly:

```sh
make -C src/alvin test
```

The suite includes:
- core conversation and memory behavior;
- image selection and camera workflows;
- news, reminder, time, and call skills;
- USA presidents knowledge;
- robotic-arm initialization, motion, and exercises;
- EnglishScript word morphology cases in `tests/words.test`.

The Alvin test target now includes the previously separate `TESTS2` list, so `words.test` is executed. A test process failure produces a non-zero Make result. The release compatibility list at `src/alvin/tests/tests.lst` contains only test scripts that currently exist in the repository.

Memory checking (Valgrind required):

```sh
make -C src/alvin memtest
```

## 5. Interactive use

After a successful build, start the ES shell with the compiled application:

```sh
es-sh -r -3 bin/alvin.eso
```

Enter `Begin.` to invoke Alvin's application entry procedure. The exact shell command and runtime options can vary by SDK release.

## 6. Lexicon development

The committed `data/words.dat` is the runtime lexicon. Its source data and generators live under `src/words/`.

```sh
make -C src/words
```

Python is required only when regenerating the lexicon. The generator pipeline consumes manual vocabulary and WordNet-derived CSV data. Preserve the upstream WordNet notice/attribution when modifying or redistributing derived data.

Use `make -C src/words clean` to remove intermediate temporary files. Use `make -C src/words distclean` only when you intentionally want to remove the committed/generated `data/words.dat` artifact.

## 7. Repository-only checks

The GitHub Actions workflow verifies:
- all test paths listed by the Alvin Makefile exist;
- the release compatibility list contains only existing test files;
- Python word-generation sources parse successfully;
- the word-data Makefile parses in dry-run mode;
- the patch has no whitespace errors.

These checks do not compile or execute Alvin. The native build and dialogue suite require the external ES SDK, runtime libraries, and data directory. Report those as unverified when that toolchain is not available.

## 8. Contribution checklist

- Preserve EnglishScript syntax and the source project's license headers.
- Add a focused `.test` dialogue for each behavior change.
- Run the full test suite with the supported SDK before claiming runtime correctness.
- Do not change generated `data/words.dat` without the corresponding source-data/generator change or an explained regeneration.
- Keep host API implementations and credentials out of this repository unless their licensing and security boundaries are clear.
- For robotics changes, validate geometry, calibration, travel limits, emergency stop, and simulator behavior before hardware execution.
- Submit changes through a feature branch and pull request; do not merge automatically.
