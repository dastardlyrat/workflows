# Generic Three-Structure Generative Build — v1.0

A domain-neutral, default-deny development framework. The Scaffold declares what may be built, the Shadow determines how to derive and verify it, and the Building receives generated artifacts. No product, language, platform, or historical implementation is assumed.

Start with `000_MASTER_BUILD_GUIDE.md`, then `100_SCAFFOLD/README.md`. The supplied scaffold is deliberately unconfigured. Python 3.10+ (standard library only) is required for the reference bootstrap tools, not for the eventual product. Run from the package root:

```sh
python 200_SHADOW/TOOLS/pipeline.py compile --scaffold 100_SCAFFOLD/PROJECT.json --out work/bootstrap
python -B -m unittest discover -s 200_SHADOW/TESTS -v
python 200_SHADOW/TOOLS/pipeline.py verify --scaffold 100_SCAFFOLD/PROJECT.json --out work/bootstrap
```

Use a fresh output directory outside the three controlled structures. The compiler writes a normalized model, blueprint and blocked queue; it does not emit product code. The included tests exercise the bootstrap implementation, not a future product. The `work/` output is disposable. Actual generators, prototype runners, authorization mechanisms, target adapters, and promotion runners require separately reviewed implementations. No external execution or network access is performed by the bootstrap.
