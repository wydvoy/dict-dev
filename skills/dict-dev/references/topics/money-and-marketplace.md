# Money and marketplace

**Use when** someone pays, earns, sells, subscribes, trades or shares costs, inside the product or because of it.
**Dictionary:** web-development/payments-commerce, game-development/monetization-liveops, databases-data/transactions-isolation, global/correctness-properties

## Thin and built out

| | Thin version | Built-out version |
|---|---|---|
| Value | A price | A clear moment where the person has already got value and paying continues it |
| Payment | The successful case | Declined, expired, duplicate, partial, refunded, disputed, wrong currency |
| Books | A "paid" flag | A ledger that can be checked against the payment provider every day |
| Two sides | Wait for both to come | A plan for which side comes first and what it gets while the other is empty |
| Trust | Star ratings | Identity, escrow or deposit, dispute steps, and protection against fake activity |
| Economy | Prices set once | Sources and sinks balanced, inflation watched, limits against exploits |

## Practices

- Describe the money flow as a ledger: every amount has a source and a destination, and the sum stays zero.
- Store amounts in the smallest unit with the currency. Define rounding once.
- Treat provider messages as repeated and out of order. Match them by identifier.
- Let people see what they will pay, change their mind and leave without asking for help. Honest design also lowers support and dispute cost.
- For a marketplace, write how the first 50 transactions happen, by hand if needed.
- For a virtual economy, simulate 1,000 users over a year before choosing numbers.

## Same problem in other fields

- Game economies: sources, sinks and exploits describe loyalty points and internal credits just as well.
- Farmers' markets: the organiser fills empty stalls on the first day.
- Escrow in property sales: the neutral party holds the risk until both sides have done their part.
- Insurance: price the rare expensive case, not the average one.

## Settle by prototype

Whether people pay, and for what. Offer the real price to real people before building the billing system, and deliver by hand.

## Proof

- The ledger matches the provider's report for a month of test traffic, to the cent.
- Every unsuccessful payment case triggered in the provider's test mode.
- A simulation of the economy with the result of the best exploit anyone found.
