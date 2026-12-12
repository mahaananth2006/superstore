# Exploratory Data Analysis (EDA) Report (Milestone 05)

**Analyzed Dataset:** [cleaned_superstore.csv](file:///c:/Users/MAHAANANTH/Desktop/data%20analysis/backend/data/cleaned_superstore.csv) (`9,977` deduplicated line items, `21` columns)  
**EDA Script:** [milestone_05_eda.py](file:///c:/Users/MAHAANANTH/Desktop/data%20analysis/scripts/milestone_05_eda.py)  
**Structured EDA Metrics:** [eda_details.json](file:///c:/Users/MAHAANANTH/Desktop/data%20analysis/backend/reports/eda_details.json)

---

## 1. Overall Commercial Performance & Profit Distribution
- **Total Transactions:** `9,977` | **Total Units Sold (`quantity`):** `37,820`
- **Total Sales:** `$2,296,195.59` | **Total Profit:** `$286,241.42`
- **Overall Profit Margin:** `12.47%` | **Average Discount:** `15.63%`
- **Average Transaction:** `$230.15` sales / `$28.69` profit
- **Profitability Split:**
  - **Profitable (`profit > 0`):** `8,043` transactions (`80.62%`)
  - **Break-Even (`profit == 0`):** `65` transactions (`0.65%`)
  - **Loss-Making (`profit < 0`):** `1,869` transactions (`18.73%`), generating `$468,422.22` in sales (`20.40%` of revenue) while incurring **`-$156,112.99` in cumulative gross losses**.

![Overall Profit Distribution](file:///c:/Users/MAHAANANTH/Desktop/data%20analysis/backend/reports/eda_charts/01_overall_profit_distribution.png)

---

## 2. Category-Wise Performance

| Category | Transactions | Total Sales | Total Profit | Profit Margin | Avg Discount | Loss Rate |
| :--- | --: | --: | --: | --: | --: | --: |
| **Technology** | 1,847 | $836,154.03 | $145,454.95 | `17.40%` | 13.23% | 14.67% |
| **Office Supplies** | 6,012 | $718,735.24 | $122,364.66 | `17.02%` | 15.74% | 14.72% |
| **Furniture** | 2,118 | $741,306.31 | $18,421.81 | `2.49%` | 17.40% | **33.66%** |

**Observation:** `Furniture` generates `32.28%` of total revenue (`$741,306.31`), nearly matching `Office Supplies`, yet delivers only `6.44%` of total profit (`$18,421.81`, `2.49%` margin), with over one-third (`33.66%`) of its transactions losing money.

![Category Performance](file:///c:/Users/MAHAANANTH/Desktop/data%20analysis/backend/reports/eda_charts/02_category_performance.png)

---

## 3. Sub-Category Performance (All 17 Sub-Categories)

### Top Profitable vs. Loss-Making Sub-Categories
- **Top 5 Profit Contributors:**
  1. `Copiers` (`Technology`): `$149,528.03` sales, **`$55,617.82` profit**, `37.20%` margin, `0.00%` loss rate (`68` orders).
  2. `Phones` (`Technology`): `$330,007.05` sales, **`$44,515.73` profit**, `13.49%` margin, `15.30%` loss rate.
  3. `Accessories` (`Technology`): `$167,380.32` sales, **`$41,936.64` profit**, `25.05%` margin, `11.74%` loss rate.
  4. `Paper` (`Office Supplies`): `$78,224.14` sales, **`$33,944.24` profit**, `43.39%` margin, `0.00%` loss rate.
  5. `Binders` (`Office Supplies`): `$203,409.17` sales, **`$30,228.00` profit**, `14.86%` margin — despite a `40.21%` loss rate (`612` losing orders out of `1,522`) linked to a `37.20%` average discount.
- **Net Loss-Making Sub-Categories (3 of 17):**
  1. `Tables` (`Furniture`): `$206,965.53` sales, **`-$17,725.48` profit**, `-8.56%` margin, `63.64%` loss rate (`26.13%` avg discount).
  2. `Bookcases` (`Furniture`): `$114,880.00` sales, **`-$3,472.56` profit**, `-3.02%` margin, `47.81%` loss rate (`21.11%` avg discount).
  3. `Supplies` (`Office Supplies`): `$46,673.54` sales, **`-$1,189.10` profit**, `-2.55%` margin, `17.37%` loss rate.
- **Lowest Positive Margin:** `Machines` (`Technology`) earned only `$3,384.76` on `$189,238.63` sales (`1.79%` margin, `38.26%` loss rate, `30.61%` avg discount).

![Sub-Category Profit and Margin](file:///c:/Users/MAHAANANTH/Desktop/data%20analysis/backend/reports/eda_charts/03_subcategory_profit_margin.png)

---

## 4. Regional, State, and City Analysis

### Regional Summary
| Region | Transactions | Total Sales | Total Profit | Profit Margin | Avg Discount | Loss Rate |
| :--- | --: | --: | --: | --: | --: | --: |
| **West** | 3,193 | $725,255.64 | $108,329.81 | `14.94%` | 10.96% | 9.96% |
| **East** | 2,845 | $678,435.20 | $91,506.31 | `13.49%` | 14.53% | 19.40% |
| **South** | 1,620 | $391,721.90 | $46,749.43 | `11.93%` | 14.73% | 15.99% |
| **Central** | 2,319 | $500,782.85 | $39,655.88 | `7.92%` | **24.03%** | **31.91%** |

### State & City Highlights
- **Top 5 Profitable States:** `California` (`$76,330.79`, `16.68%` margin), `New York` (`$74,015.46`, `23.81%` margin), `Washington` (`$33,368.24`, `24.08%` margin), `Michigan` (`$24,428.09`, `32.19%` margin, `0.00%` loss), `Virginia` (`$18,597.95`, `26.33%` margin, `0.00%` loss).
- **Bottom 5 Loss-Making States:**
  1. `Texas` (`Central`): `$170,124.54` sales, **`-$25,750.98` profit** (`-15.14%` margin, `37.05%` avg discount, `49.44%` loss rate).
  2. `Ohio` (`East`): `$77,976.76` sales, **`-$16,959.32` profit** (`-21.75%` margin, `32.50%` avg discount, `44.44%` loss rate).
  3. `Pennsylvania` (`East`): `$116,496.36` sales, **`-$15,565.40` profit** (`-13.36%` margin, `32.88%` avg discount, `47.44%` loss rate).
  4. `Illinois` (`Central`): `$80,162.54` sales, **`-$12,601.65` profit** (`-15.72%` margin, `38.92%` avg discount, `51.73%` loss rate).
  5. `North Carolina` (`South`): `$55,603.16` sales, **`-$7,490.91` profit** (`-13.47%` margin, `28.35%` avg discount, `27.31%` loss rate).
- **Top Cities:** `New York City` (`$62,013.90`), `Los Angeles` (`$30,431.43`), `Seattle` (`$29,121.68`).
- **Worst Loss Cities:** `Philadelphia` (`-$13,843.21`), `Houston` (`-$10,175.18`), `San Antonio` (`-$7,299.05`), `Lancaster, OH` (`-$7,149.62`), `Chicago` (`-$6,648.33`).

![Regional and State Performance](file:///c:/Users/MAHAANANTH/Desktop/data%20analysis/backend/reports/eda_charts/04_regional_and_state_performance.png)

---

## 5. Discount & Profitability Analysis

### Zero-Discount vs. Discounted Comparison
- **Zero-Discount (`0%`, `4,787` orders):** `$320,844.41` total profit, `$67.02` avg profit, **`0.00%` loss rate (`0` loss orders)**.
- **Discounted (`> 0%`, `5,190` orders):** **`-$34,602.98` net profit**, `-$6.67` avg profit, **`36.01%` loss rate (`1,869` loss orders)**.

### Discount Tier Breakdown
| Discount Tier | Transactions | Total Sales | Total Profit | Profit Margin | Loss Rate |
| :--- | --: | --: | --: | --: | --: |
| `No Discount (0%)` | 4,787 | $1,087,277.56 | $320,844.41 | `29.51%` | `0.00%` |
| `Low (1%-20%)` | 3,799 | $846,432.82 | $100,754.78 | `11.90%` | `13.77%` |
| `Moderate (21%-40%)` | 459 | $233,856.53 | -$35,805.41 | `-15.31%` | **`90.20%`** |
| `High (>40%)` | 932 | $128,628.69 | -$99,552.35 | `-77.40%` | **`100.00%`** |

### Category × Discount Interaction
- At `No Discount (0%)`, all three categories earn healthy margins (`Furniture`: `22.73%`, `Office Supplies`: `29.51%`, `Technology`: `33.96%`).
- At `Low (1%-20%)`, `Furniture` margin compresses sharply to `5.09%` (`25.17%` loss rate), whereas `Office Supplies` (`16.48%`) and `Technology` (`14.72%`) remain solid.
- Above `20%` discount, every category switches to negative net margin: `Furniture` drops to `-18.37%` (`21%-40%`) and `-70.85%` (`>40%`); `Technology` drops to `-8.78%` (`21%-40%`) and `-50.83%` (`>40%`); `Office Supplies` drops to `-119.27%` (`>40%`, zero orders in `21%-40%`).

![Discount Impact Analysis](file:///c:/Users/MAHAANANTH/Desktop/data%20analysis/backend/reports/eda_charts/05_discount_impact_analysis.png)

---

## 6. Segment, Ship Mode, and Quantity Analysis

### Customer Segment
| Segment | Transactions | Total Sales | Total Profit | Profit Margin | Avg Discount | Loss Rate |
| :--- | --: | --: | --: | --: | --: | --: |
| **Consumer** | 5,183 | $1,160,832.77 | $134,007.44 | `11.54%` | 15.83% | 19.35% |
| **Corporate** | 3,015 | $706,070.13 | $91,954.98 | `13.02%` | 15.82% | 18.41% |
| **Home Office** | 1,779 | $429,292.68 | $60,279.00 | `14.04%` | 14.72% | 17.48% |

### Ship Mode
| Ship Mode | Transactions | Total Sales | Total Profit | Profit Margin | Avg Discount | Loss Rate |
| :--- | --: | --: | --: | --: | --: | --: |
| **Standard Class** | 5,955 | $1,357,316.35 | $163,969.23 | `12.08%` | 16.02% | 19.68% |
| **Second Class** | 1,943 | $459,177.05 | $57,446.65 | `12.51%` | 13.86% | 15.75% |
| **First Class** | 1,537 | $351,380.47 | $48,953.66 | `13.93%` | 16.46% | 19.06% |
| **Same Day** | 542 | $128,321.72 | $15,871.89 | `12.37%` | 15.27% | 18.08% |

**Observation:** Both `Segment` (`11.54%`–`14.04%`) and `Ship Mode` (`12.08%`–`13.93%`) exhibit relatively narrow margin spreads compared to `Category` (`2.49%`–`17.40%`) and `Discount Tier` (`-77.40%`–`29.51%`).

![Segment and Ship Mode](file:///c:/Users/MAHAANANTH/Desktop/data%20analysis/backend/reports/eda_charts/06_segment_and_shipmode.png)

---

## 7. Statistical Correlations & Quantity Patterns
- **Pearson Correlations:**
  - `discount` vs. `profit_margin_pct`: **`r = -0.8644`** (very strong negative linear correlation)
  - `discount` vs. `profit`: **`r = -0.2197`**
  - `sales` vs. `profit`: **`r = +0.4791`**
  - `quantity` vs. `profit_margin_pct`: **`r = -0.0052`** (negligible relationship)
- **Spearman Rank Correlations (robust to skewed tails):**
  - `discount` vs. `profit`: **`rho = -0.5435`** | `discount` vs. `profit_margin_pct`: **`rho = -0.6453`**
  - `sales` vs. `profit`: **`rho = +0.5184`** | `quantity` vs. `profit`: **`rho = +0.2343`**
- **Note on Causation vs. Correlation:** Because the dataset lacks unit cost (`COGS`), list price, and promotional reason codes, statistical correlation demonstrates a strong *association* between higher discount rates and lower/negative profit margins—consistent with arithmetic price compression—while unobserved confounders (e.g., clearance of slow-moving inventory, competitive regional pricing, or freight costs in `Tables`/`Bookcases`) may also contribute to loss-making orders.

![Correlation and Quantity](file:///c:/Users/MAHAANANTH/Desktop/data%20analysis/backend/reports/eda_charts/07_correlation_and_quantity.png)

---

## 8. Top Multi-Dimensional Loss Hotspots (`Region × Sub-Category × Discount Tier`)
The 5 largest cumulative loss pockets are:
1. **Central × Office Supplies (`Binders`) × `High (>40%)`:** `232` orders (all at `80%` avg discount), **`-$21,903.16` profit**, `100.0%` loss rate.
2. **East × Technology (`Machines`) × `High (>40%)`:** `15` orders (`70%` avg discount), **`-$13,990.19` profit**, `100.0%` loss rate.
3. **East × Furniture (`Tables`) × `Moderate (21%-40%)`:** `80` orders (`37.38%` avg discount), **`-$11,025.38` profit**, `97.5%` loss rate.
4. **Central × Office Supplies (`Appliances`) × `High (>40%)`:** `67` orders (`80%` avg discount), **`-$8,629.64` profit**, `100.0%` loss rate.
5. **South × Office Supplies (`Binders`) × `High (>40%)`:** `132` orders (`70%` avg discount), **`-$8,404.47` profit**, `100.0%` loss rate.

