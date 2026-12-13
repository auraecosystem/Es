# EnglishScript and Alvin AI

EnglishScript is a natural-language-oriented programming environment. This repository contains the word data and the Alvin AI application built on top of the EnglishScript runtime.

Alvin is a conversational, programmable assistant: users can teach it facts and procedures using English sentences. Its application layer also contains domain knowledge and integrations for media, reminders, news, telephony, and robotics. These capabilities depend on runtime and host-device support; source-level procedures alone do not guarantee that a device integration is available.

## Repository map

| Path | Purpose |
| --- | --- |
| `src/words/` | Word-list sources, WordNet-derived data, and generators for `data/words.dat`. |
| `data/words.dat` | Generated/committed lexicon consumed by the EnglishScript runtime. |
| `src/alvin/es/main.es` | Alvin application entry point and top-level conversation orchestration. |
| `src/alvin/es/alvin_basic.es` | Standard library and domain modules included by Alvin. |
| `src/alvin/es/alvin.es` | Alvin identity, basic knowledge, and knowledge-query procedures. |
| `src/alvin/es/conversation.es` | User conversation behavior and response handling. |
| `src/alvin/es/AlvinRobot.es` | Natural-language model of the robotic arm and its actuators. |
| `src/alvin/tests/` | Scripted interaction and regression tests. |
| `bin/` | Compiled Alvin application output (`alvin.eso`); do not hand-edit generated binaries. |

## Architecture at a glance

1. **Lexicon preparation:** Python scripts combine manually curated vocabulary and WordNet-derived noun, verb, adjective, and adverb data into `data/words.dat`.
2. **EnglishScript runtime:** The separate ES SDK parses and executes `.es` source and test scripts. This repository does not contain the complete runtime toolchain.
3. **Alvin knowledge and procedures:** `alvin_basic.es` imports the domain vocabulary and skills; `alvin.es` defines Alvin's identity and core knowledge behavior.
4. **Conversation orchestration:** `main.es` initializes the robotic arm and starts user and LLM conversation procedures.
5. **Host integrations:** Device/runtime functions such as image selection, camera, TTS, telephony, network, and robotics are exposed through the runtime/host API. Their availability must be verified in the target host.
6. **Regression suite:** `.test` files express expected dialogues, facts, questions, and skill behavior against the compiled `.eso` application.

See [docs/architecture.md](docs/architecture.md) for component details, [docs/development.md](docs/development.md) for setup/build/testing, and [docs/audit.md](docs/audit.md) for the source audit and remediation findings.

## Prerequisites

- A supported C/C++ build environment and GNU Make.
- Python 3 for lexicon generation (the committed `data/words.dat` is already available for normal consumers).
- The compatible EnglishScript SDK, including `es-c`, `es-test`, headers, and libraries.
- The companion `tmmath` library where required by the SDK/runtime build.
- The SDK data directory containing the runtime's required data files.

The Alvin Makefile defaults to a sibling checkout layout:

```text
workspace/
├── Es/          # this repository
├── es/          # EnglishScript SDK/runtime
└── tmmath/      # math support library
```

Override `ES_INCLUDE_PATH`, `ES_LIBRARY_PATH`, `ES_DATA_PATH`, and `ES_PATH` when your SDK is installed elsewhere. See [docs/development.md](docs/development.md).

## Build and test

From the repository root:

```sh
make
make test
make clean
```

Or build/test Alvin directly:

```sh
make -C src/alvin
make -C src/alvin test
```

The test target includes both the Alvin dialogue/skill tests and `tests/words.test`. A failing test now returns a non-zero make status instead of being reported as a successful target.

To run with memory checking (requires Valgrind):

```sh
make -C src/alvin memtest
```

To inspect the interactive runtime, after building:

```sh
es-sh -r -3 bin/alvin.eso
```

Then enter `Begin.` to start the application.

## Continuous integration

GitHub Actions runs repository-level checks for the test inventory, Python syntax, Makefile parsing, and whitespace errors. The full native build and Alvin runtime tests require the external ES SDK and companion libraries; CI does not claim those runtime tests passed unless that toolchain is provisioned.

## License and attribution

The repository includes the GNU Lesser General Public License v2.1. Some lexicon material is derived from Princeton WordNet and has its own attribution and license notice. Preserve the notices in distributed copies. See [LICENSE](LICENSE) and [data/NOTICE](data/NOTICE) where present. Commercial licensing information is maintained by the upstream EnglishScript project.

## Upstream

The original EnglishScript project and its release information are maintained at [EnglishScript/english-script](https://github.com/EnglishScript/english-script) and [englishscript.com](https://www.englishscript.com/).
