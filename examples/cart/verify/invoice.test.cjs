const test = require('node:test')
const assert = require('node:assert/strict')
const invoice = require('../src/invoice.cjs')
const checkout = require('../src/checkout.cjs')
test('invoice and checkout agree on mixed quantities', () => {
  const items = [{cents:450,quantity:3}, {cents:25,quantity:2}]
  assert.equal(invoice(items).invoiceCents, 1400)
  assert.equal(checkout(items).chargeCents, 1400)
})
test('a zero quantity adds nothing', () => {
  assert.equal(invoice([{cents:55,quantity:0}]).invoiceCents, 0)
})
