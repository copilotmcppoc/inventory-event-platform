# Ground truth
1. Available stock is `on_hand - reserved`.
2. SHIPPED reduces on_hand and reserved by the same quantity.
3. Event sequence must be exactly current version + 1.
4. Projection ignores duplicate or older events.
5. Likely defect: projection accepts sequence gaps, while aggregate rejects them.
