# One fix. Two callers.

A cart with three items at $4.50 should total **$13.50**. The example charges **$4.50**. Both checkout and invoices rely on the same function.

## Start locally

Use Node.js 22 or later and Git. Copy just the [cart folder](../examples/cart/) into an empty directory outside any existing repository, and open a terminal there. No dependency installation is needed.

```sh
git clone --depth 1 https://github.com/IAH-FIT/sego-pai
cp -r sego-pai/examples/cart ~/sego-cart
cd ~/sego-cart
git init
git add package.json src test verify
git commit -m "Record original cart example"
git rev-parse HEAD
node --test test/total.test.cjs
```

If Git refuses the commit, set `git config user.name` and `git config user.email` first. The last command should pass two tests and fail one. Record the commit and the failure. Choose either the agent path or the local path below.

## Try it with your agent

[Request an invitation](https://segopai.ai/early-access/). Once connected, use the SEGO Code tools in your AI app. For clients that ask for the remote MCP endpoint, use `https://mcp.segopai.ai/mcp` and follow your onboarding instructions. Keep credentials out of the conversation.

Give your agent this assignment.

> Fix the shared total so each line contributes unit price in cents times quantity. Preserve the checkout and invoice interfaces. Change only `src/total.cjs`. Name `test/total.test.cjs` in `test_files`. Show me the exact files and maximum credit charge before sending anything. Wait for my approval. Return the patch for local review.

Approve only the following five files if the scope and price are right.

- [package.json](../examples/cart/package.json)
- [src/total.cjs](../examples/cart/src/total.cjs)
- [src/checkout.cjs](../examples/cart/src/checkout.cjs)
- [src/invoice.cjs](../examples/cart/src/invoice.cjs)
- [test/total.test.cjs](../examples/cart/test/total.test.cjs) — protected

Keep `verify/` local. If a patch is returned, inspect it against the recorded commit. Apply it on a fresh branch in the example repository. [Agent instructions](../AGENTS.md) cover the handoff.

## Or try the same check offline

Skip the connector. Create a branch with `git switch -c cart-fix`. In `src/total.cjs`, replace the return line with this local demonstration fix.

```js
  return items.reduce((sum, item) => sum + item.cents * item.quantity, 0)
```

## Verify either path

In the example copy, before committing any change, run the following.

```sh
git status --short
git diff HEAD
node --test test/total.test.cjs verify/invoice.test.cjs
```

Only the shared calculation should change. Expect five passing tests. The two additional checks cover an invoice with several quantities and a line with a quantity of zero. Both callers must agree on **$14.00** for the mixed order.

This is a teaching example with integer cents and specified quantities. A local fix demonstrates the verification process. Only a submitted and completed job can demonstrate connector delivery.

[Privacy](PRIVACY.md) · [Back to SEGO PAI](../README.md)
