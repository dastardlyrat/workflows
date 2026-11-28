# Use and integrate the callable registry

Guidance: heuristically generated from user source. The module and example remain distinct: callable-registry.mjs retains the registered source bytes; example.mjs supplies a small local integration.

## Import the module

Keep the `.mjs` extension and use an ES-module entry point. Import `CallableRegistry` and `createDefaultDeepCloneEngine` as shown in example.mjs. The module declares no external package imports. Use the checked Node version in VALIDATION.json to reproduce the supplied checks.

## Create the registry and engine

Create a registry, then create a default clone engine attached to that registry. Reuse the pair for the callable types that belong together. The default engine rejects raw functions, permits accessors by its stored option, and preserves prototypes by default. The accessor option is not enforced elsewhere in this source, so use ordinary data properties for the starting integration.

## Register local behavior

Register a stable type ID such as `math.add.v1` with a factory that returns a function. Keep mutable callable state in `internalData` and construction parameters in `constructorData`; arbitrary mutable closure state outside those objects is not covered by the example's state-copy result. Duplicate registration is rejected by default.

A registry's class/type checks do not establish a factory's provenance or permission to run. Your application must decide which local factories it admits. Do not turn an incoming descriptor into permission to install or execute a new factory.

## Create and invoke a callable

Use `registry.create(typeId, constructorData, internalData, { cloneEngine })`. The wrapper clones the supplied constructor and internal data in separate operations, calls the registered factory, and requires a function result. Invoke it through `.call(...)` or `.run(...)`.

The example uses amountToAdd 5 and executionCount 0. Its first call with 10 returns result 15 and count 1.

## Clone and inspect owned state

Use `cloneEngine.clone(original)` or `original.clone()`. In the example, cloning after the first call copies count 1. Calling the clone and then the original produces count 2 in each independent internalData object.

That result covers the example's plain state. The constructor and descriptor export clone constructorData and internalData separately, and some built-in branches do not insert into the same cycle map used by object/map/set shells. Shared references across fields and repeated built-in objects need their own evidence before your integration relies on them.

## Reconstruct a descriptor

Use `original.toDescriptor()` and reconstruct the locally produced result through `registry.createFromDescriptor(descriptor, { cloneEngine })`. The registry must already contain the callable type's factory. The example rebuilds a descriptor whose state count is 2; one call returns count 3 while the original remains at 2.

Before accepting a descriptor from another source, your application must validate its kind, schema version, allowed type ID and data shape against its own contract. The module's descriptor recognizer checks kind and a nonempty type ID but does not validate schemaVersion. The package does not add an admission layer or patch this behavior.

Descriptor metadata is emitted by toDescriptor, but createFromDescriptor does not automatically forward descriptor.metadata. If you intentionally carry metadata, inspect and supply it through the creation options. Define what is permitted before doing so. The worked example does not depend on metadata.

## Handle unsupported values and policy branches

The default engine rejects unregistered functions; the permissive helper retains raw function references rather than cloning their behavior. WeakMap, WeakSet and Promise branches throw. Accessor functions are copied by reference by the descriptor helper. These are material input boundaries when choosing data for your application.

Keep the starting integration on plain data and registered behavior. Preserve failures and the input that caused them. Do not interpret a successful smoke check as support for every object graph or runtime.

## Review the two execution results

VALIDATION.json records the existing source smoke check and the packaged example, each invoked once. The source check exercises its listed callable-state and ordinary circular-object cases. The example adds a locally produced descriptor reconstruction with plain state. Neither establishes accessor-policy enforcement, schema admission, metadata preservation, arbitrary graph identity or factory trust.

The earlier static report is sanitized; source-line locators and unresolved findings remain reviewable. It describes the earlier static-only run; the current execution evidence belongs to VALIDATION.json.

## Decide the next change

Choose the application's allowed callable types, data schemas, metadata policy, error handling and required object graphs before expanding the integration. Repairs to the original module, additional runtime experiments or wider application integration require their own concrete scope.
