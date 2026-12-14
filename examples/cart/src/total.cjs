module.exports = function total(items) {
  return items.reduce((sum, item) => sum + item.cents, 0)
}
