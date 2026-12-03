# hypernet-address

**PROPOSAL ONLY. Not accepted. Not a database interface.**

This crate is an experimental implementation of proposal 3 of the text grammar of Hypernet addresses
(`Hypernet Structure/0/0.1 - Hypernet Core/0.1.3 - Database Layer/0.1.3.4 - Decisions/address-grammar/proposal-3.md`).
It exists so that persons can test the proposal and find faults in it.

Do not depend on this crate. Do not store, exchange or index these values as database identifiers. Do not use
these types as a storage key, a sort key, a map key or the input of a digest. The grammar, the limits
and the order of components can change with no compatibility and no migration. The database can refuse a
text that this crate accepts. If this crate and the proposal do not agree, the proposal is correct.

This crate does not make random numbers and does not know which addresses exist. It has no dependencies.

## Use

```
cargo test
cargo run --bin hnaddr -- check 1.1.3
printf "1.10\n1.2\n1.2.5\n" | cargo run --bin hnaddr -- tree
```

## Find a fault

Find a text that the proposal permits and this crate refuses, or the opposite, or two addresses that this crate
puts in an order that the proposal does not give. Open an issue with the label `fault`.
