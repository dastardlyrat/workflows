# Worked example: plan a small document index

This checkout-only sample fills out the three structures for a fictional local document index. The v1.0 package stays unchanged and its default Scaffold remains blank. There is no real document collection, network access, or generated product in this example.

1. [Scaffold](100_SCAFFOLD/README.md): two fictional owners, three units, explicit dependencies, and a quarantined decision.
2. [Shadow](200_SHADOW/README.md): inspect the derived order, expected handoff, and refusal case.
3. [Building](300_BUILDING/README.md): review the reserved output destinations and what a later implementation would need to prove.

## Run the planning bootstrap

From the Three-Structure project directory, use Python 3.10+ and choose a fresh output location outside the three controlled structures:

```sh
python -B 200_SHADOW/TOOLS/pipeline.py compile --scaffold examples/document-index/100_SCAFFOLD/PROJECT.json --out work/document-index-plan
python -B 200_SHADOW/TOOLS/pipeline.py verify --scaffold examples/document-index/100_SCAFFOLD/PROJECT.json --out work/document-index-plan
```

Expect exactly three planning JSON files. Check the [expected summary](200_SHADOW/EXPECTED.json) and confirm the Building stays untouched. A successful verify does not run product tests, establish permission, or create anything on the blueprint's reserved paths.

**Checked in a disposable checkout:** compile and verify matched the expected order, six declared test obligations, and three blocked units. Quarantining the required decision caused refusal without creating outputs. The v1.0 bootstrap's 18 tests also passed. These are planning checks only.

This example was added after the [original v1.0 snapshot](https://github.com/dastardlyrat/workflows/tree/611e2321746a8ba65bd66e8f3a3693a9a0567949/three-structure-generative-build) and is now covered by the [refreshed checkout manifest](../../PACKAGE_MANIFEST.sha256). [Return to the project README](../../README.md) or the [checkout reading guide](../../../project-guides/three-structure-build.md).
