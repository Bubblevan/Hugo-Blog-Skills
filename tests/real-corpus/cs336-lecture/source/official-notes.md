# Official lecture notes (sanitized)

Grouped-query attention uses fewer key/value heads than query heads. Multiple query heads can therefore share a key/value head.

The notes describe this as a memory and bandwidth trade-off for key/value storage and transfer. They do not state that RMSNorm guarantees training stability.
