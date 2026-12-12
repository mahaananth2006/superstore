# Dataset Understanding Report (Milestone 02)

**Dataset:** [SampleSuperstore.csv](file:///c:/Users/MAHAANANTH/Desktop/data%20analysis/samplesuperstore/SampleSuperstore.csv)  
**Profiling Script:** [milestone_02_dataset_understanding.py](file:///c:/Users/MAHAANANTH/Desktop/data%20analysis/scripts/milestone_02_dataset_understanding.py)  
**Environment:** Python (`pandas 3.1.2`, `numpy 2.5.5`)

---

## 1. Dataset Loading
The dataset was loaded directly from `samplesuperstore/SampleSuperstore.csv` using `pandas.read_csv()`. All 9,994 records and 13 columns loaded cleanly without parsing errors.

---

## 2. First Five Records (`df.head(5)`)

| Index | Ship Mode | Segment | Country | City | State | Postal Code | Region | Category | Sub-Category | Sales | Quantity | Discount | Profit |
| :-: | :--- | :--- | :--- | :--- | :--- | :-: | :--- | :--- | :--- | --: | --: | --: | --: |
| 0 | Second Class | Consumer | United States | Henderson | Kentucky | 42420 | South | Furniture | Bookcases | 261.9600 | 2 | 0.00 | 41.9136 |
| 1 | Second Class | Consumer | United States | Henderson | Kentucky | 42420 | South | Furniture | Chairs | 731.9400 | 3 | 0.00 | 219.5820 |
| 2 | Second Class | Corporate | United States | Los Angeles | California | 90036 | West | Office Supplies | Labels | 14.6200 | 2 | 0.00 | 6.8714 |
| 3 | Standard Class | Consumer | United States | Fort Lauderdale | Florida | 33311 | South | Furniture | Tables | 957.5775 | 5 | 0.45 | -383.0310 |
| 4 | Standard Class | Consumer | United States | Fort Lauderdale | Florida | 33311 | South | Office Supplies | Storage | 22.3680 | 2 | 0.20 | 2.5164 |

---

## 3. Last Five Records (`df.tail(5)`)

| Index | Ship Mode | Segment | Country | City | State | Postal Code | Region | Category | Sub-Category | Sales | Quantity | Discount | Profit |
| :-: | :--- | :--- | :--- | :--- | :--- | :-: | :--- | :--- | :--- | --: | --: | --: | --: |
| 9989 | Second Class | Consumer | United States | Miami | Florida | 33180 | South | Furniture | Furnishings | 25.248 | 3 | 0.2 | 4.1028 |
| 9990 | Standard Class | Consumer | United States | Costa Mesa | California | 92627 | West | Furniture | Furnishings | 91.960 | 2 | 0.0 | 15.6332 |
| 9991 | Standard Class | Consumer | United States | Costa Mesa | California | 92627 | West | Technology | Phones | 258.576 | 2 | 0.2 | 19.3932 |
| 9992 | Standard Class | Consumer | United States | Costa Mesa | California | 92627 | West | Office Supplies | Paper | 29.600 | 4 | 0.0 | 13.3200 |
| 9993 | Second Class | Consumer | United States | Westminster | California | 92683 | West | Office Supplies | Appliances | 243.160 | 2 | 0.0 | 72.9480 |

---

## 4. Shape (Total Rows and Columns)
- **Total Rows:** `9,994`
- **Total Columns:** `13`

---

## 5. Column Names
`['Ship Mode', 'Segment', 'Country', 'City', 'State', 'Postal Code', 'Region', 'Category', 'Sub-Category', 'Sales', 'Quantity', 'Discount', 'Profit']`

---

## 6. Data Types (`df.dtypes`)

| Column | Inferred Pandas Dtype | Analytical Role |
| :--- | :--- | :--- |
| `Ship Mode` | `str` | Categorical |
| `Segment` | `str` | Categorical |
| `Country` | `str` | Categorical (constant single value) |
| `City` | `str` | Categorical / Geographic |
| `State` | `str` | Categorical / Geographic |
| `Postal Code` | `int64` | Stored as numeric, semantically a 5-digit geographic identifier (note: `min = 1040` indicates leading zeros were dropped on integer import) |
| `Region` | `str` | Categorical / Geographic |
| `Category` | `str` | Categorical |
| `Sub-Category` | `str` | Categorical |
| `Sales` | `float64` | Numerical (Continuous) |
| `Quantity` | `int64` | Numerical (Discrete) |
| `Discount` | `float64` | Numerical (Continuous / Tiered) |
| `Profit` | `float64` | Numerical (Continuous, Target Variable) |

---

## 7. Numerical Columns (Inferred)
`['Postal Code', 'Sales', 'Quantity', 'Discount', 'Profit']`  
*(Note: While `Postal Code` is inferred as `int64`, the four true quantitative analytical columns are `Sales`, `Quantity`, `Discount`, and `Profit`.)*

---

## 8. Categorical Columns (Inferred)
`['Ship Mode', 'Segment', 'Country', 'City', 'State', 'Region', 'Category', 'Sub-Category']`

---

## 9. Descriptive Statistics

### Numerical Columns (`df[numerical_cols].describe()`)

| Statistic | Postal Code | Sales | Quantity | Discount | Profit |
| :--- | --: | --: | --: | --: | --: |
| `count` | 9,994 | 9,994 | 9,994 | 9,994 | 9,994 |
| `mean` | 55,190.38 | 229.8580 | 3.7896 | 0.1562 | 28.6569 |
| `std` | 32,063.69 | 623.2451 | 2.2251 | 0.2065 | 234.2601 |
| `min` | 1,040 | 0.4440 | 1 | 0.0000 | -6,599.9780 |
| `25%` | 23,223 | 17.2800 | 2 | 0.0000 | 1.7288 |
| `50%` (median) | 56,430.5 | 54.4900 | 3 | 0.2000 | 8.6665 |
| `75%` | 90,008 | 209.9400 | 5 | 0.2000 | 29.3640 |
| `max` | 99,301 | 22,638.4800 | 14 | 0.8000 | 8,399.9760 |

### Categorical Columns (`df[categorical_cols].describe()`)

| Statistic | Ship Mode | Segment | Country | City | State | Region | Category | Sub-Category |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `count` | 9,994 | 9,994 | 9,994 | 9,994 | 9,994 | 9,994 | 9,994 | 9,994 |
| `unique` | 4 | 3 | 1 | 531 | 49 | 4 | 3 | 17 |
| `top` | Standard Class | Consumer | United States | New York City | California | West | Office Supplies | Binders |
| `freq` | 5,968 | 5,191 | 9,994 | 915 | 2,001 | 3,203 | 6,026 | 1,523 |

---

## 10. Unique Values Summary

- **`Ship Mode` (4):** `Standard Class` (5,968), `Second Class` (1,945), `First Class` (1,538), `Same Day` (543)
- **`Segment` (3):** `Consumer` (5,191), `Corporate` (3,020), `Home Office` (1,783)
- **`Country` (1):** `United States` (9,994)
- **`City` (531):** Top 5: `New York City` (915), `Los Angeles` (747), `Philadelphia` (537), `San Francisco` (510), `Seattle` (428)
- **`State` (49):** Top 5: `California` (2,001), `New York` (1,128), `Texas` (985), `Pennsylvania` (587), `Washington` (506)
- **`Postal Code` (631):** Top 5: `10035` (263), `10024` (230), `10009` (229), `94122` (203), `10011` (193)
- **`Region` (4):** `West` (3,203), `East` (2,848), `Central` (2,323), `South` (1,620)
- **`Category` (3):** `Office Supplies` (6,026), `Furniture` (2,121), `Technology` (1,847)
- **`Sub-Category` (17):** `Binders` (1,523), `Paper` (1,370), `Furnishings` (957), `Phones` (889), `Storage` (846), `Art` (796), `Accessories` (775), `Chairs` (617), `Appliances` (466), `Labels` (364), `Tables` (319), `Envelopes` (254), `Bookcases` (228), `Fasteners` (217), `Supplies` (190), `Machines` (115), `Copiers` (68)
- **`Sales` (5,825 unique):** Top repeated values: `12.96` (56), `15.552` (39), `19.44` (39), `25.92` (36), `10.368` (36)
- **`Quantity` (14 unique, integer range 1–14):** `3` (2,409), `2` (2,402), `5` (1,230), `4` (1,191), `1` (899), `7` (606), `6` (572), `9` (258), `8` (257), `10` (57), `11` (34), `14` (29), `13` (27), `12` (23)
- **`Discount` (12 discrete rates):** `0.0` (4,798), `0.2` (3,657), `0.7` (418), `0.8` (300), `0.3` (227), `0.4` (206), `0.6` (138), `0.1` (94), `0.5` (66), `0.15` (52), `0.32` (27), `0.45` (11)
- **`Profit` (7,287 unique):** Top repeated values: `0.0` (65), `6.2208` (43), `9.3312` (38), `5.4432` (32), `3.6288` (32)

---

## 11. Target Variable Understanding (`Profit`)
In alignment with our **Superstore Sales & Profit Analysis** objective, the primary target outcome variable is **`Profit`** (supported by derived profitability status and profit margin):

- **Total Records:** `9,994` (non-null count = `9,994`)
- **Profitable Transactions (`Profit > 0`):** `8,058` (`80.63%`)
- **Break-Even Transactions (`Profit == 0`):** `65` (`0.65%`)
- **Loss-Making Transactions (`Profit < 0`):** `1,871` (`18.72%`)
- **Aggregate Commercial Totals:**
  - Total `Sales`: `$2,297,200.86` (`2,297,200.8603`)
  - Total `Profit`: `$286,397.02` (`286,397.0217`)
  - Overall Profit Margin (`Total Profit / Total Sales`): `12.47%`
- **Distribution Characteristics:**
  - Range: `-$6,599.98` (`-6599.9780`) to `$8,399.98` (`8399.9760`)
  - Central Tendency: Mean = `$28.66` (`28.6569`), Median = `$8.67` (`8.6665`)
  - Spread: Standard Deviation = `$234.26` (`234.2601`), IQR = `$27.64` (`Q1 = 1.7288`, `Q3 = 29.3640`)
  - Skewness: `7.5614` (strongly right-skewed with extreme positive and negative tail values)

### Key Initial Observations for Milestone 03 (Preprocessing)
1. **No Nulls Observed in Count:** All 13 columns report `count = 9,994`, though whitespace, duplicate rows, and subtle anomalies must still be audited in Milestone 03.
2. **Identifier Formatting:** `Postal Code` was inferred as `int64` (`min = 1040`), meaning 4-digit integers represent 5-digit ZIP codes with dropped leading zeros—this should be standardized to zero-padded 5-character strings (`str`) during preprocessing.
3. **Constant Column:** `Country` has only 1 unique value (`United States`), which is useful context for geographic scope.
4. **Heavy Skew & Extreme Values:** `Sales` (`max = 22,638.48`) and `Profit` (`min = -6,599.98`, `max = 8,399.98`) contain extreme values that should be inspected (not blindly dropped, since large B2B orders or deep-discount losses may be genuine transactions).

