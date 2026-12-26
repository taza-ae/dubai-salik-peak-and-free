# How much of Dubai’s peak toll did free trips offset?

Apply AED 6, 4 and 0 to Salik’s published trip counts. Compare with AED 4 for each of those same trips, check reconstructed value against toll usage fees and repeat after removing the transition quarter.

### Main table · 12 rows

Field | Type | Definition
---|---|---
| `period` | string | Period label, including overlapping subtotals |
| `peak_pct` | number | AED 6 share of the three bands in percent |
| `off_peak_pct` | number | AED 4 share of the three bands in percent |
| `zero_pct` | number | AED 0 share of the three bands in percent |
| `zero_of_all_pct` | number | AED 0 trips divided by all trips in percent |
| `mean_aed` | number | Mean base toll including AED 0 |
| `paying_mean_aed` | number | Mean base toll for positive tariffs |
| `premium_aed_m` | number | AED 2 times peak trips in millions |
| `offset_aed_m` | number | AED 4 times zero-rate trips in millions |
| `net_aed_m` | number | Difference from a flat AED 4 in millions |
| `offset_pct` | number | Share of peak premium offset, percent |
| `difference_pct` | number | Net difference as percent of flat-rate total |
| `peak_value_pct` | number | AED 6 share of reconstructed toll value in percent |

A blank CSV field or JSON null denotes missing or inapplicable data. [All tables and columns](tables.json) · [Method and definitions](METHOD.md)
