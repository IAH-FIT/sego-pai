const total = require('./total.cjs')
module.exports = items => ({ invoiceCents: total(items) })
