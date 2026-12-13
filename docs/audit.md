# Repository audit: EnglishScript / Alvin

**Repository:** `auraecosystem/Es`  
**Audited branch:** `draft`  
**Audit date:** 2026-12-13  
**Change branch:** `audit/alvin-build-docs-ci`

## Executive summary

This is an EnglishScript application and lexicon repository, not a self-contained LLM service or a standalone native application. Alvin is authored primarily in EnglishScript source. The repository compiles that source into an `.eso` application using the separate ES SDK and runs scripted dialogue tests with the SDK's test runner.

The source demonstrates a distinctive natural-language knowledge model, conversation procedures, skill examples, and robotics domain logic. The main engineering weakness identified in this pass was not a syntax defect in the EnglishScript itself: the Makefile hierarchy could mask failed sub-builds and failed test scripts, producing false-green results. The test inventory also omitted the separate word morphology suite and retained a reference to a test file that no longer exists.

The change branch corrects those build/test reporting defects, adds inventory validation and repository-level CI, and documents the application architecture and development requirements. The native SDK build and dialogue tests have not been run in this environment.

## Scope and method

Reviewed the repository metadata, default branch, root README and Makefiles, Alvin build/test Makefile, application entry point, core identity and conversation modules, domain include list, selected device/network/robot modules, lexicon generator Makefile and Python sources, test suite declarations, representative dialogue tests, and license notice.

This was a source/configuration review. No hardware was connected, no device APIs were invoked, and no external SDK was available for a native compile or runtime test.

## Findings

| ID | Severity | Finding | Status |
| --- | --- | --- | --- |
| ES-001 | High | Root and `src/` Makefiles looped over subdirectories without reliably propagating child failures. | Fixed on change branch |
| ES-002 | High | Alvin's `%.test` recipe converted a failed `es-test` invocation into a successful shell status after printing a failure message. | Fixed on change branch |
| ES-003 | High | `TESTS2` declared `tests/words.test` but the `test` target did not depend on it. | Fixed on change branch |
| ES-004 | Medium | Release compatibility list referenced `tests/robot.test`, which is absent from the checked-out branch. | Fixed on change branch |
| ES-005 | Medium | No repository-level CI workflow was present in the reviewed root tree. | Static CI added on change branch |
| ES-006 | Medium | Build assumes sibling SDK and math-library paths, and the default data path names a separate `english-script/data` checkout. Dependency versions are not pinned by this repository. | Documented; dependency pinning remains |
| ES-007 | Medium | `main.es` invokes robotic-arm initialization as part of `To begin.`, making the default startup path hardware/host-integration dependent. | Documented; capability gate remains |
| ES-008 | Medium | LLM conversation behavior is expressed in application procedures, but the transport, authentication, retry, timeout, and lifecycle contract belongs to the external runtime/host layer and is not fully specified here. | Documented; integration contract remains |
| ES-009 | Medium | Image, camera, telephony, network, and device operations rely on host/runtime functions. Source declarations and scripted tests do not prove that production adapters are present, authorized, or safe. | Documented; adapter audit remains |
| ES-010 | Medium | The news skill source contains fixed example statements rather than a demonstrated live, attributed news-feed implementation. | Documented; product behavior needs clarification |
| ES-011 | Medium | Robotics source/tests encode motor, geometry, and movement assumptions, but this repository does not establish a complete hardware safety case, calibration procedure, emergency-stop path, or physical acceptance test. | Documented; hardware validation remains |
| ES-012 | Low | The original README did not explain the repository/runtime boundary, test suite, SDK prerequisites, or current development workflow. | Rewritten on change branch |

## Detailed observations

### Build and test reliability

The root and source-level Makefiles previously used shell loops whose final status could hide an earlier failing subdirectory. The Alvin pattern rule similarly printed a failed test status but ended with a successful command. This undermined CI and local developer confidence because a failed compiler/test process could be mistaken for success.

The change branch uses fail-fast recursive Make invocations and lets the test runner's non-zero exit status fail the target. The previously separate word morphology test is now part of the normal Alvin test target. The stale release-list entry was removed.

### Runtime and application boundary

`src/alvin/es/main.es` imports the application modules, defines an LLM conversation procedure, and starts user and LLM conversations from the entry procedure. It also initializes the robotic arm during startup. The actual ES compiler, test runner, shared libraries, runtime data, and host-side implementations are outside this repository's application source boundary.

This separation should be made explicit in deployment packaging: Alvin's `.eso` artifact needs a compatible runtime and the required host adapters. A source-level feature should not be described as an available production integration until its host implementation and permissions are verified.

### Skills and external side effects

The application source contains image selection/display, camera, TTS, telephony, network, reminders, news, and robotics-related procedures. The host layer should expose these through narrow typed interfaces with validation and explicit authorization. Natural-language statements should never be treated as permission to execute arbitrary native operations.

The news module contains example content that is statically defined in source. The reminder module expresses reminder intent in knowledge/procedure terms. A live news provider, durable scheduler, OS notification delivery, and failure/retry semantics are not demonstrated by the inspected source files.

### Robotics

The robotic-arm model includes a controller, actuator descriptions, dimensions, joints, and motion-related procedures. The test fixtures contain expected actuator and motion values. These are useful behavioral specifications but are not evidence of safe motion on a physical robot.

Before enabling physical execution, require independent hardware limits, calibration validation, collision/travel bounds, a dead-man or equivalent operator control, emergency stop, fault handling, and a simulator/hardware-in-the-loop test profile. Startup should not require a robot when running in a non-robot deployment.

### Lexicon pipeline

The lexicon is built from manually maintained vocabulary and WordNet-derived datasets using Python scripts. The generated `data/words.dat` is committed. The existing word-data Makefile intentionally retains this tracked file during `clean` and provides a separate `distclean` target. Preserve the data provenance and WordNet notice when updating or redistributing it.

## Validation performed on the change branch

- Created an isolated feature branch from the reviewed `draft` head.
- Confirmed all 17 test paths declared across `TESTS` and `TESTS2` are represented by the validator's parsed inventory.
- Executed the inventory validator against a temporary fixture with all declared paths and release-list entries; it returned exit code 0.
- Re-fetched the committed branch files and reviewed the resulting Makefile, documentation, script, and workflow contents.
- Compared the feature branch with `draft`; it was ahead of the base at the time of comparison and had no base-branch divergence.

Not run:
- Native `make all` or `make test` against the real ES SDK.
- Alvin dialogue tests using `es-test`.
- Valgrind/memory checks.
- Device, network, camera, telephony, or robotic-arm hardware tests.
- End-to-end LLM transport tests.

## Recommended next engineering sequence

1. Pin and document a known-compatible ES SDK and `tmmath` revision; provide a reproducible developer/container environment.
2. Run the full native build and dialogue suite in CI once those dependencies can be installed reproducibly.
3. Add a host capability manifest and make hardware/device skills optional at startup.
4. Specify the LLM adapter contract: provider configuration, authentication, timeout, retries, cancellation, message schema, and audit logging.
5. Replace static news examples with a provider adapter that records source and retrieval time; keep sample fixtures separate from production data.
6. Implement durable reminder scheduling with timezone, recurrence, delivery, cancellation, and permission semantics.
7. Add simulator-backed robotics tests and a documented hardware safety checklist before physical execution.
8. Add focused regression cases for every bug fix and skill change, keeping scripted dialogue fixtures deterministic.

## Overall assessment

**Application concept:** interesting and technically distinctive.  
**Repository reproducibility:** partial; external SDK dependency is not pinned.  
**Build/test confidence before this branch:** low because failures could be masked.  
**Build/test confidence after this branch:** improved for error propagation and static inventory checks; native runtime confidence remains unverified.  
**Production readiness:** not established by this source-only audit.
