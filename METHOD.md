# Comparing Salik tariff bands

Run `python3 build.py --check` from the repository root with Python 3.9 or later. The offline script tests volume and value reconciliations and compares the generated tables, controls and figures byte for byte. Omit `--check` to regenerate them.

## Underlying facts

[The observation file](inputs/observations.csv) records selected numerical facts in millions from Salik Company PJSC filings through Dubai Financial Market. [The source register](inputs/sources.json) gives a direct link per code. The operational performance tables identify trip counts and the financial performance tables identify usage fees. Compare the rows for the current and prior year. The four documents are:

- [Q1 2026](https://feeds.dfm.ae/documents/2026/May/11/181d5638-6873-4105-8cab-f9440f72ff56/Salik%20Q1%202026%20Press%20Release%20EN.Pdf.pdf#page=2) supplies both first quarters.
- [Q2 2026](https://feeds.dfm.ae/documents/2026/Aug/5/9069488c-a65b-4802-aaca-09c4748d7296/Salik%20Q2%202026%20Press%20Release%20EN.Pdf.pdf#page=2) supplies both second quarters.
- [Q3 2026](https://feeds.dfm.ae/documents/2026/Nov/13/29cfbd25-21de-4eca-baae-f8cf9e99b547/Salik%20Q3%202026%20Press%20Release%20EN.Pdf.pdf#page=2) supplies both third quarters and both January–September totals.
- [FY 2025](https://feeds.dfm.ae/documents/2026/Mar/4/4d4caff5-fd80-47ae-901d-121ac8d430dc/Salik%20FY%202025%20Press%20.pdf#page=2) supplies the fourth quarter and the full year.

`total` includes trips outside the three rate bands. `classified` is the reported chargeable total. `peak`, `off` and `zero` are the reported AED 6, AED 4 and AED 0 trips. `usage` is toll usage fee revenue in AED million. The inputs are hand-transcribed figures. The build verifies arithmetic, so consult the linked filings to check transcription. No Salik reports or customer data are distributed.

The [January transition note](https://www.salik.ae/-/media/Salik/Components/IR/DocumentationResources/Result-and-Reports/Financial-statements/2025/Q3/Salik-Earnings-Presentation-9M-2025.pdf#page=10) explains the AED 4 classification before 31 January 2025. [Salik’s VAT disclosure](https://feeds.dfm.ae/documents/2026/May/22/2d9de89d-e273-4fad-bc1d-83857588a7af/General%20Disclosure%2022%205%202026%20FVS.Pdf.pdf#page=1) covers VAT charged from 1 June 2026. We use the face values of the published bands throughout.

## Main fields

In [data.csv](data.csv) and [records.json](records.json), `period` selects seven quarters, two reported nine-month periods, a full year and two constructed April–September periods. Never sum overlapping windows. The latter two combine Q2 and Q3 directly. The nine-month and annual totals come from the filings and may differ slightly from summed quarters.

Let P, O and Z denote peak, off-peak and zero-rate counts in millions. N is P + O + Z. V is 6P + 4O in AED million.

- `peak_pct`, `off_peak_pct` and `zero_pct` divide each count by N. `zero_of_all_pct` divides Z by total trips instead. Each percentage field multiplies the ratio by 100.
- `mean_aed` equals V / N. `paying_mean_aed` equals V / (P + O). `peak_value_pct` is the percentage of V contributed by 6P.
- `premium_aed_m` equals 2P. `offset_aed_m` equals 4Z. `net_aed_m` equals 2P − 4Z, which is V − 4N. `offset_pct` expresses 4Z as a percentage of 2P. `difference_pct` expresses the net as a percentage of 4N.

## Checks and sensitivity

[audit.csv](audit.csv) compares N with the reported group and V with reported usage. The residual is estimated less reported. We vary each printed count independently by at most 0.05 million, or 0.10 for a sum of two quarters. To bound the net and offset ratio, pair the lowest P with the highest Z and vice versa. Estimated toll value can move by up to ten times that count allowance. The usage figure has another unit of the same rounding allowance. These conservative arithmetic bounds do not describe sampling errors.

[change.csv](change.csv) uses the same period of 2026 minus 2025. The three count changes are in millions. The volume effect is the change in N multiplied by the 2025 V/N. The mix effect is 2026 N times the change in V/N. These sum to the estimated change in V. `usage_change_aed_m` compares reported fees. Both effects are in AED million. Another order of calculation could shift the interaction between components. This is an accounting identity with no causal interpretation.

The interactive comparison takes trip counts already classified into bands. It does not assign gates, determine exemptions or calculate tax. A zero peak count leaves the offset ratio undefined. An empty selection leaves the mean and all shares undefined.
