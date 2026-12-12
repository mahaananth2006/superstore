# Data Preprocessing Summary Report (Milestone 03)

**Raw Dataset:** [SampleSuperstore.csv](file:///c:/Users/MAHAANANTH/Desktop/data%20analysis/samplesuperstore/SampleSuperstore.csv)  
**Cleaned Dataset:** [cleaned_superstore.csv](file:///c:/Users/MAHAANANTH/Desktop/data%20analysis/backend/data/cleaned_superstore.csv)  
**Preprocessing Script:** [milestone_03_preprocessing.py](file:///c:/Users/MAHAANANTH/Desktop/data%20analysis/scripts/milestone_03_preprocessing.py)

---

## Step 1: Data Quality Check

| Check Category | Finding | Details |
| :--- | :--- | :--- |
| **Raw Dimensions** | `9,994` rows × `13` columns | All records loaded cleanly. |
| **Missing / Null Values** | `0` nulls across all 13 columns | Every column had `9,994` non-null entries; `0` empty strings. |
| **Exact Duplicate Rows** | `17` duplicate records found | Identical across all 13 columns (e.g., identical city/ZIP, sub-category, sales, quantity, discount, profit). |
| **Data Type Issues** | `Postal Code` inferred as `int64` | **449 records** had 4-digit integers (e.g., `1040`) because leading zeros were stripped on numeric import. |
| **Categorical Consistency** | `0` whitespace / casing errors | All 8 categorical columns had `0` leading/trailing spaces and `0` case mismatches. |
| **Invalid Numeric Ranges** | `0` invalid records | `0` rows with `Sales <= 0`, `0` with `Quantity <= 0`, and `0` with `Discount < 0` or `> 1`. |

---

## Step 2: Data Cleaning
1. **Missing Values:** Verified `0` nulls and `0` blank strings; no imputation was needed.
2. **Duplicate Removal:** Removed `17` exact duplicate rows (`drop_duplicates(keep="first")`), reducing row count from `9,994` to `9,977`.
   - Impact of removing the 17 exact duplicates:
     - `Sales`: `-$1,005.27` (`$2,297,200.8603` → `$2,296,195.5903`, `0.044%` difference)
     - `Profit`: `-$155.5991` (`$286,397.0217` → `$286,241.4226`, `0.054%` difference)
     - `Quantity`: `-53` units (`37,873` → `37,820`)
3. **Data Type & Format Correction:** Converted `Postal Code` to a 5-character zero-padded string (`zfill(5)`), restoring leading zeros for all `449` Northeast 4-digit codes. Explicitly enforced `float64` on `Sales`, `Discount`, `Profit` and `int64` on `Quantity`.

---

## Step 3: Data Standardization
1. **Normalized Column Names (`snake_case`):**
   - `Ship Mode` → `ship_mode`
   - `Segment` → `segment`
   - `Country` → `country`
   - `City` → `city`
   - `State` → `state`
   - `Postal Code` → `postal_code`
   - `Region` → `region`
   - `Category` → `category`
   - `Sub-Category` → `sub_category`
   - `Sales` → `sales`
   - `Quantity` → `quantity`
   - `Discount` → `discount`
   - `Profit` → `profit`
2. **Text & Numeric Formatting:** Stripped whitespace across all 9 text/identifier columns and standardized numeric precision (`sales`, `discount`, `profit` rounded cleanly to 4 decimal places).

---

## Step 4: Data Transformation & Outlier Handling
Added **8 analytical columns** (bringing total columns from `13` to `21`):

| New Column | Type | Definition / Purpose |
| :--- | :--- | :--- |
| `profit_margin_pct` | `float64` | `(profit / sales) * 100`, rounded to 2 decimal places (`0.0` if `sales == 0`). |
| `unit_sales_price` | `float64` | `sales / quantity`, representing effective post-discount revenue per unit. |
| `is_loss` | `int` (`0`/`1`) | Binary encoding: `1` if `profit < 0`, else `0`. |
| `profit_status` | `str` | Categorical label: `"Profitable"`, `"Break-Even"`, or `"Loss"`. |
| `discount_tier` | `str` | Bucketed discount level: `"No Discount (0%)"`, `"Low (1%-20%)"`, `"Moderate (21%-40%)"`, `"High (>40%)"`. |
| `sales_tier` | `str` | Bucketed transaction size: `"Low (<$50)"`, `"Medium ($50-$200)"`, `"High ($200-$500)"`, `"Enterprise (>$500)"`. |
| `is_sales_outlier_iqr` | `int` (`0`/`1`) | IQR outlier flag for `sales` (`Q1=17.30`, `Q3=209.97`, `IQR=192.67`, `Upper=498.975`): **1,167 rows (`11.70%`)**. |
| `is_profit_outlier_iqr` | `int` (`0`/`1`) | IQR outlier flag for `profit` (`Q1=1.7262`, `Q3=29.3720`, `IQR=27.6458`, `Lower=-39.7425`, `Upper=70.8407`): **1,881 rows (`18.85%`)**. |

### Outlier Handling Rationale
Outliers in `sales` and `profit` were **flagged rather than deleted**, because high-value commercial orders (e.g., copiers/machines/tables) and deep-discount losses are genuine business events. Dropping them would systematically understate revenue and conceal the most severe profit losses.

---

## Step 5: Validation (Raw vs. Cleaned Comparison)

| Validation Metric | Raw Dataset | Cleaned Dataset | Status |
| :--- | --: | --: | :--- |
| **Row Count** | `9,994` | `9,977` | Verified (`-17` duplicates removed) |
| **Column Count** | `13` | `21` | Verified (`+8` analytical columns) |
| **Total Null Values** | `0` | `0` | Passed |
| **Exact Duplicate Rows** | `17` | `0` | Passed |
| **5-Digit `postal_code` Count** | `9,545` (`449` were 4-digit) | `9,977` (`100%` 5-digit) | Passed |
| **Derived Column Integrity** | N/A | `is_loss` matches `profit < 0`; all `profit_margin_pct` finite | Passed |
| **Total Sales** | `$2,297,200.8603` | `$2,296,195.5903` | Reconciled (`-$1,005.27`) |
| **Total Profit** | `$286,397.0217` | `$286,241.4226` | Reconciled (`-$155.5991`) |
| **Overall Profit Margin** | `12.47%` | `12.47%` | Consistent |

