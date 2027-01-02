<p align="center"><a href="https://taza.ae/research/studies/dubai-salik-peak-and-free/?utm_source=github&utm_medium=referral&utm_campaign=dubai-salik-peak-and-free&utm_content=cover"><img src="cover.jpg" alt="Across Salik’s network in January–September 2026, zero-rate trips offset 57.3% of the extra AED 2 on peak trips relative to a flat AED 4. The same journeys would have cost about AED 132.6 million less at a flat rate, before VAT." width="100%"></a></p>

# How much of Dubai’s peak toll did free trips offset?

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25669649.svg)](https://doi.org/10.5281/zenodo.25669649) &nbsp; **January 2025–September 2026** · [Read the study on Taza](https://taza.ae/research/studies/dubai-salik-peak-and-free/) · [Research library](https://taza.ae/research/studies/)

**[Try the interactive comparison](https://taza.ae/research/desk/dubai-salik-peak-and-free/explore.html)** · [Hugging Face](https://huggingface.co/datasets/taza-ae/dubai-salik-peak-and-free) · [Notebook](study.ipynb) · [Source CSV](data.csv) · [Method](METHOD.md) · [العربية](#بالعربية)

For every AED 100 that peak tolls added to the price of driving through Dubai’s Salik gates, **zero-rate trips took about AED 57 back off**. The figure was almost identical in the first nine months of 2025 and 2026, even as the number of trips in the three tariff bands fell by more than 50 million.

The arithmetic starts with the old flat AED 4. A peak trip at AED 6 adds two dirhams. A zero-rate trip takes away four. **One free trip balances two peak trips.** Across the network in January–September 2026 there was one free trip for every 3.49 peak trips.

Using the traffic recorded in those months, the three tariffs came to about **AED 132.6 million more** than charging AED 4 for each of the same journeys, before VAT. That comes to an average of roughly 32 fils extra per trip in the three bands.

[Compare seven quarters](data.csv) · [Check against reported toll fees](audit.csv) · [Split the change into traffic and price mix](change.csv) · [Source figures](inputs/observations.csv)

> This comparison holds the number and timing of trips fixed. We cannot observe how people would have driven if Salik had kept a flat tariff. The free journeys and the peak journeys may belong to entirely different drivers.

## How 44.5 million free trips enter the bill

Salik’s [nine-month disclosure to Dubai Financial Market](https://feeds.dfm.ae/documents/2026/Nov/13/29cfbd25-21de-4eca-baae-f8cf9e99b547/Salik%20Q3%202026%20Press%20Release%20EN.Pdf.pdf#page=2) includes three trip counts under the heading “chargeable trips”. One of them carries a tariff of zero. To see how much each band contributes, we put all three on the same AED 4 baseline.

| January–September 2026 | Trips, millions | At AED 4 each, AED m | At published base rates, AED m | Difference, AED m |
|---|---:|---:|---:|---:|
| Peak, AED 6 | 155.3 | 621.2 | 931.8 | +310.6 |
| Off-peak, AED 4 | 219.6 | 878.4 | 878.4 | 0.0 |
| Zero rate | 44.5 | 178.0 | 0.0 | −178.0 |
| **Sum of bands** | **419.4** | **1,677.6** | **1,810.2** | **+132.6** |

The extra AED 310.6 million on peak trips is easy to see. The other side of the calculation never appears as cash paid to a motorist. It is the **AED 178 million** those zero-rate trips would have cost at four dirhams each. Divide 178 by 310.6 and the offset comes to 57.3%.

The band counts are published to one decimal place in millions. They add up to 419.4 million, slightly above the 419.3 million total printed alongside them. We use the individual bands for all tariff calculations and retain the published total as a separate check.

![Share of the AED 2 peak supplement offset by the AED 4 difference on each zero-rate trip. The share exceeded half in each of seven quarters.](chart.svg)

The offset exceeded half in **every one of the seven reported quarters** from January 2025 through September 2026. It was highest in January–March 2026 at 60.3%, then fell to 53.5% in the next quarter. The averages over nine months conceal that variation.

## How much does the average crossing cost?

Three figures can all be correct, depending on which crossings you count.

- **AED 4.83** was the average base rate for the 374.9 million trips carrying a positive tariff in the first nine months of 2026.
- **AED 4.32** was the average after bringing the 44.5 million zero-rate trips into the calculation.
- **AED 3.13** was the reported toll usage revenue divided by all 577.8 million trips, including discounted movements outside those three bands.

The third figure describes revenue spread across the whole network. An individual driver cannot select an AED 3.13 toll. Likewise, saying that one in ten trips was free needs a denominator. The zero-rate band represents **10.6% of trips classified into the three bands** and **7.7% of all recorded trips**. The latter percentage counts only the named zero-rate band. It does not attempt to count every exemption or discount.

![Peak journeys represent 37% of trips in the three tariff bands, yet account for 51.5% of the estimated toll value before VAT.](mix.svg)

The AED 4 band is still the largest by number of trips. Yet in 2026 the smaller peak band brought in a larger share of the reconstructed value in each of the three quarters. In January–September, AED 6 trips represented **37.0% of the journeys and 51.5% of the toll value** across the three bands.

## Did peak travel really grow?

Read the first nine months together and the count in the AED 6 band rises by **3.1 million**, from 152.2 million to 155.3 million. Read only April through September and it falls by **11.4 million**, from 113.0 million to 101.6 million.

The tariff calendar matters. Salik introduced variable pricing on 31 January 2025. In its [explanation of the first quarter](https://www.salik.ae/-/media/Salik/Components/IR/DocumentationResources/Result-and-Reports/Financial-statements/2025/Q3/Salik-Earnings-Presentation-9M-2025.pdf#page=10), Salik assigns trips that generated revenue during the preceding 30 days to the AED 4 band. Someone passing a gate during the morning rush on those January days still paid four dirhams. The published AED 6 count cannot trace that person’s rush-hour travel back to the beginning of the year.

![The number of trips charged AED 6 rose by 14.4 million in the first quarter of 2026 versus 2025. The count fell by 8.4 million in the second quarter and 3 million in the third.](peak.svg)

| Period | Change in AED 6 trips, millions | Change in AED 4 trips, millions | Change in AED 0 trips, millions |
|---|---:|---:|---:|
| January–March | +14.4 | −31.6 | +5.0 |
| April–June | −8.4 | −16.0 | −3.2 |
| July–September | −3.0 | −7.6 | −0.8 |
| **January–September** | **+3.1** | **−55.1** | **+0.9** |
| **April–September** | **−11.4** | **−23.6** | **−4.0** |

The published nine-month totals can differ slightly from added quarters because each figure is rounded separately. The April–September comparison uses two complete quarters of variable pricing in both years. Even then we cannot separate the influence of changes in traffic, the days of the week, holidays and wider events. These are counts in price bands. They cannot measure congestion or the number of drivers who changed their usual departure time.

## Why the network collected less as the mean rose

The three bands together carried an average base toll of AED 4.28 in January–September 2025 and AED 4.32 a year later. Over that same period, Salik’s reported usage fees fell by **AED 202.3 million**. Two steps explain how those figures fit together.

First, keep the 2025 average and substitute the smaller 2026 trip count. That cuts the reconstructed value by AED 218.5 million. Then use the 2026 distribution across tariffs. That adds AED 16.7 million back. The combined fall is AED 201.8 million, within half a million of the change in reported fees.

| Same period a year apart | Fewer trips at the earlier mean | Change in tariff mix | Reconstructed change | Reported change |
|---|---:|---:|---:|---:|
| January–September | −218.5 | +16.7 | −201.8 | −202.3 |
| April–September | −168.0 | +5.2 | −162.8 | −162.2 |

All figures are AED million. The choice of which step comes first affects the split between the first two columns. The total change stays the same. In both windows, lower trip volume accounts for a substantially larger amount than the change in the mix of rates.

## What would put a driver back at AED 4?

Take a driver with 12 peak trips, 24 ordinary trips and four free trips. The peak premium is AED 24 and the offset is AED 16. The base cost comes to AED 168 over 40 trips, or AED 4.20 per trip. A flat AED 4 would have cost AED 160.

If two of the ordinary trips had instead fallen in the zero-rate band, the premium and offset would both be AED 24. Changing the number of ordinary trips alone, while leaving the other counts untouched, changes the average but leaves the dirham gap unchanged.

The interactive comparison uses counts in each rate band so drivers can enter their own mix. Use only movements already assigned to those bands. A route passing multiple gates can have special charging rules. The calculation does not infer those rules from a street address or the number of gates on a map.

**Does the calculation include VAT?** All comparisons use base tariffs. [Salik’s disclosure](https://feeds.dfm.ae/documents/2026/May/22/2d9de89d-e273-4fad-bc1d-83857588a7af/General%20Disclosure%2022%205%202026%20FVS.Pdf.pdf#page=1) announced a 5% VAT charge from 1 June 2026. The nine-month window spans that date, so adding 5% to the entire January–September total would misstate the charge to drivers.

## How close are the estimates?

We checked each period against Salik’s toll usage fees, keeping fines, tag activation and other revenue separate. For January–September 2026 the band calculation gives AED 1,810.2 million against reported fees of AED 1,809.8 million. If each printed band count differs from the unrounded count by up to 50,000 trips, the net difference against a flat rate lies between **AED 132.3 million and AED 132.9 million**.

The same rounding test puts the offset between 57.23% and 57.39% in 2026. The range for January–September 2025 is 57.21% to 57.38%. The ranges overlap. The two estimates agree to one decimal place, and the source precision gives little reason to rank one above the other.

The [method and source register](METHOD.md) link the four Salik filings, define each denominator and document the rounding checks.

## بالعربية

<p dir="rtl" lang="ar">عوّضت الرحلات ذات التعرفة الصفرية في نظام سالك بدبي نحو ٥٧٫٣٪ من الزيادة الناتجة عن تعرفة الذروة خلال الأشهر التسعة الأولى من عام ٢٠٢٦، مقارنةً برسم ثابت قدره أربعة دراهم للرحلة. فالرحلة المجانية الواحدة تعوّض الزيادة البالغة درهمين في كلٍّ من رحلتين وقت الذروة.</p>

<p dir="rtl" lang="ar">بلغت الزيادة الصافية المقدّرة ١٣٢٫٦ مليون درهم قبل ضريبة القيمة المضافة، مع تثبيت عدد الرحلات وتوقيتها. وبلغ متوسط التعرفة الأساسية ٤٫٣٢ دراهم عند احتساب الرحلات المجانية ضمن فئات التعرفة الثلاث. وارتفع عدد رحلات فئة الستة دراهم في الأشهر التسعة الأولى بمقدار ٣٫١ ملايين رحلة مقارنةً بعام ٢٠٢٥، لكنه انخفض بمقدار ١١٫٤ مليون رحلة عند مقارنة الفترة من أبريل إلى سبتمبر فقط. وبدأ تطبيق التعرفة المتغيّرة في ٣١ يناير ٢٠٢٥.</p>

## What is in this release

How does your mix of Salik trips compare with Dubai’s? [Open the tool](https://taza-ae-dubai-data-desk.static.hf.space/dubai-salik-peak-and-free/explore.html) to change the inputs, download the selected rows or share the comparison. The [complete kit](https://taza-ae-dubai-data-desk.static.hf.space/dubai-salik-peak-and-free/dubai-salik-peak-and-free.zip) includes an offline copy in `explore.html`.

**Main table · 12 rows** · [CSV](data.csv) · [JSON](records.json) · [Parquet](data.parquet) · [Field definitions](DATA-DICTIONARY.md) · [Schema](datapackage.json)

- [audit.csv](audit.csv) · 12 rows
- [change.csv](change.csv) · 5 rows

### Reproduce the analysis

Run `python3 build.py --check` from the extracted folder. [METHOD.md](METHOD.md) describes the inputs, requirements and checks. The [notebook](study.ipynb) works with the local tables. Run `python3 notebook.py` for the same calculation in a terminal.

### Charts and syndication

[High-resolution PNG](chart.png) · Editable SVGs · [Chart](chart.svg) · [Mix](mix.svg) · [Peak](peak.svg)

[Download the story metadata](story.json) for the key result, scope, limitations and attribution. Use the following HTML to publish a chart with a credit and a link to the interactive version.

```html
<iframe title="How much of Dubai’s peak toll did free trips offset?" src="https://taza.ae/research/desk/dubai-salik-peak-and-free/embed.html" width="100%" height="720" loading="lazy" referrerpolicy="no-referrer" style="border:0"></iframe>
<p>Source · <a href="https://taza.ae/research/studies/dubai-salik-peak-and-free/">Taza Research (taza.ae)</a> · How much of Dubai’s peak toll did free trips offset?<br>Data from Salik Company PJSC · results filed with Dubai Financial Market.</p>
```

> [Taza Research (taza.ae)](https://taza.ae/research/studies/dubai-salik-peak-and-free/), “How much of Dubai’s peak toll did free trips offset?” v1.0.0. Data from Salik Company PJSC · results filed with Dubai Financial Market. https://doi.org/10.5281/zenodo.25669649

[Data and artwork terms](NOTICE.md) · [Software licence](LICENSE) · [Citation](CITATION.cff) · [File checksums](SHA256SUMS)

### Related Taza studies

- [When does the last direct Dubai Metro train leave?](https://github.com/taza-ae/dubai-last-metro)
- [Dubai monthly rent payments. What does zero interest cost?](https://github.com/taza-ae/dubai-monthly-rent-payments)
- [Taza Data Desk · all studies and downloads](https://taza-ae-dubai-data-desk.static.hf.space/)
