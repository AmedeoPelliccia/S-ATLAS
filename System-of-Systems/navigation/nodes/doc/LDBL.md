[System of Systems](../../README.md) · [Source](../../../Lifecycle-Data-Base-List/LDBL-SATLAS-A-00.md)

# Lifecycle Database List

`core/LDBL`

Locate the owner of each fact and follow a transfer from final assembly to publication review.

[Open the full document](../../../Lifecycle-Data-Base-List/LDBL-SATLAS-A-00.md)

## Outgoing relationships

- This node → identifies the owner of each fact in → [Authoritative sources](../core/SSOT.md) · `SSOT`
- This node → defines the records indexed by → [CLDB](../core/CLDB.md) · `CLDB`
- This node → defines publication intake into → [CSDB](../core/CSDB.md) · `CSDB`

## Incoming relationships

- [Aircraft Products Lifecycle Model](APLM.md) → uses evidence from sources listed in → This node · `APLM`
- [Technical specification · WD05](WD05.md) → assigns custody through → This node · `WD05`
