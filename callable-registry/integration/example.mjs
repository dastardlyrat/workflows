import assert from 'node:assert/strict';
import {
  CallableRegistry,
  createDefaultDeepCloneEngine
} from './callable-registry.mjs';

// Register local behavior. State belongs to each callable instance.
const registry = new CallableRegistry();
const cloneEngine = createDefaultDeepCloneEngine(registry);
registry.register('math.add.v1', ({ constructorData, internalData }) => {
  return function addValue(inputNumber) {
    internalData.executionCount += 1;
    return {
      result: inputNumber + constructorData.amountToAdd,
      executionCount: internalData.executionCount
    };
  };
});

const original = registry.create(
  'math.add.v1',
  { amountToAdd: 5 },
  { executionCount: 0 },
  { cloneEngine }
);
const firstResult = original.call(10);
const cloned = cloneEngine.clone(original);
const cloneResult = cloned.call(10);
const secondOriginalResult = original.call(10);

assert.notEqual(original, cloned);
assert.notEqual(original.internalData, cloned.internalData);
assert.deepEqual(firstResult, { result: 15, executionCount: 1 });
assert.deepEqual(cloneResult, { result: 15, executionCount: 2 });
assert.deepEqual(secondOriginalResult, { result: 15, executionCount: 2 });

// Rebuild from a locally produced descriptor with the same registered type.
const descriptor = original.toDescriptor();
const rebuilt = registry.createFromDescriptor(descriptor, { cloneEngine });
const rehydratedResult = rebuilt.call(10);
assert.deepEqual(rehydratedResult, { result: 15, executionCount: 3 });
assert.equal(original.internalData.executionCount, 2);

console.log(JSON.stringify({
  ok: true,
  firstResult,
  cloneResult,
  secondOriginalResult,
  rehydratedResult
}, null, 2));
