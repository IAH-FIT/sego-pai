const total = require('./total.cjs')
module.exports = items => ({ chargeCents: total(items) })
