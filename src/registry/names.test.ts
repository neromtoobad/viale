import { test } from 'node:test';
import assert from 'node:assert/strict';
import { nameKey } from './names.ts';

test('one name key per shop name: case, spaces, punctuation and width variants collide', () => {
  const k = nameKey('The Bottle Shop');
  for (const v of ['the bottle shop', 'THE BOTTLE SHOP ', 'The Bottle-Shop', 'The  Bottle_Shop.', 'Ｔｈｅ Ｂｏｔｔｌｅ Ｓｈｏｐ']) assert.equal(nameKey(v), k, v);
  assert.notEqual(nameKey('The Bottle Shop 2'), k);
  assert.notEqual(nameKey('Viale Flowers'), k);
  assert.equal(nameKey(''), '');
  assert.equal(nameKey(undefined), '');
  assert.equal(nameKey({ toString: () => 'x' }), 'x'); // card text is untrusted: never throws
});
