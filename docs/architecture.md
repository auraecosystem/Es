# Architecture

## System boundary

This repository is the application and lexicon layer. The EnglishScript compiler, interpreter/test runner, headers, and runtime libraries are supplied by a separate SDK checkout or installation. The Alvin executable is compiled from EnglishScript source into `bin/alvin.eso`; it is not a standalone native executable by itself.

## Data and build flow

```text
manual vocabulary ─┐
WordNet noun data ─┤
WordNet verb data ─┤
WordNet adjective ├─> src/words Python generators ─> data/words.dat
WordNet adverb data┘                                  │
                                                     ▼
src/alvin/es/*.es ─> ES compiler (es-c) ─> bin/alvin.eso
                                                     │
src/alvin/tests/*.test ─> ES test runner (es-test) ──┘
```

The generated lexicon is committed so normal consumers can use it without regenerating WordNet-derived data. The word-data Makefile's normal `clean` target intentionally retains this tracked artifact; `distclean` is the explicit target that removes it.

## Alvin source layers

- **Entry point — `src/alvin/es/main.es`:** imports core knowledge, application procedures, network definitions, robotic-arm model, and conversation logic. Its `To begin.` procedure initializes the robotic arm and starts user and LLM conversations.
- **Core knowledge — `alvin.es`:** defines Alvin's identity and basic knowledge-query procedures.
- **Standard/domain library — `alvin_basic.es`:** includes runtime, language, time, media, life, social, geography, science, electronics, education, computing, and skill modules.
- **Conversation — `conversation.es`:** defines user-facing dialogue, memory updates, and responses.
- **LLM interaction — `main.es`:** a separate procedure consumes LLM statements/questions/requests and maps them to Alvin's memory and response procedures. The external LLM transport/host integration is not implemented by this source file alone.
- **Device integrations — `ext_api.es`, `tmp_network.es`, and related modules:** declare or call host-provided functions for device operations. A declared function is an integration contract, not proof that the host implementation exists or is safe on every platform.
- **Robotics — `AlvinRobot.es` and `robot.es`:** represent a robotic arm, its controller, motors, joints, links, motion parameters, and host-level operations. Physical movement requires a compatible controller/firmware, calibrated hardware, limits, and safety interlocks.

## Test model

The `.test` files are scripted conversations. Prefixes and expected dialogue lines are interpreted by the ES test runner; they are not ordinary unit tests that can be run with Python. The test target compiles the Alvin application first and then runs both the application/skill suite and the word morphology suite.

Tests that refer to camera, image, phone, network, news, or robot operations may be exercising mocked/test-runner host behavior. Passing such a script does not establish that the corresponding production device integration is deployed.

## Trust and safety boundaries

1. Treat user statements and retrieved content as input, not executable instructions.
2. Keep host functions behind explicit, validated adapters; do not let natural-language text call arbitrary native functions.
3. Validate arguments, units, device identity, and authorization before any physical or external side effect.
4. Put hard travel/angle/speed/current limits in the hardware controller as well as the application layer.
5. Make external LLM/network credentials runtime configuration, never source constants or committed files.
6. Persist user memory with explicit ownership, deletion, and export semantics.

## Known architectural gaps to investigate

- The repository Makefiles assume sibling `es` and `tmmath` checkouts by default; the dependency versions are not pinned here.
- `main.es` starts both user and LLM conversations, but the full transport contract and lifecycle need documentation in the SDK/host integration.
- Several skill procedures are examples or prototypes; their source presence does not prove a live service exists.
- Robotics tests contain hardware-specific assumptions and need a documented simulator/fixture profile before they can be treated as hardware acceptance tests.
- The current application entry point initializes the robotic arm unconditionally; deployments without robot hardware should have a supported capability/configuration gate.
