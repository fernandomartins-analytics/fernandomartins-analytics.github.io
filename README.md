# Fernando Martins · Business & Data Analytics

I work in strategy and growth in Porto, Portugal. These five TechOf projects show how I approach business questions, check data quality and explain the consequences of analytical choices.

[**View the live portfolio →**](https://fernandomartins-analytics.github.io/) · [LinkedIn](https://www.linkedin.com/in/josefernandopmartins/) · [Portfolio source](index.html)

## Selected projects

Each link opens a walkthrough on this page. Expand the technical examples to inspect the calculations. Group projects use “we” to describe the team's work. The repository contains selected extracts and aggregate results, with no individual survey records.

| Project | What to look for |
| --- | --- |
| [TechOf · GaYme Changing Business · Python + Power BI](#gayme-changing) | A global median suggested higher pay for LGBQ+ developers. In each of seven eligible countries, the comparison went the other way for people with 5–9 years of experience. |
| [TechOf · NYC Taxi · Power BI](#nyc-taxi) | The busiest hour was 3 pm. The highest average charge was around 4 am. The two dashboards answer different scheduling questions. |
| [TechOf · Global Superstore · Excel](#global-superstore) | Order IDs repeat across markets. We built a two-field return match before comparing net sales, profit and volume. |
| [TechOf · Titanic · Python](#titanic) | First-class survival exceeded third-class survival by 38.8 percentage points. The analysis also shows why the treatment of missing ages matters. |
| [TechOf · AdventureWorks · SQL Server](#adventureworks) | June sales were roughly 43% above the monthly baseline. We built the index using only complete years and checked whether higher sales also meant higher margins. |

<a id="gayme-changing"></a>

## TechOf · GaYme Changing Business · Python + Power BI

<details>
<summary>Power BI report · 4 images</summary>

![Executive overview](assets/overview.webp)

The 3.51% pay gap covers all eligible salary records. The 9.1% comparison focuses on respondents with 5–9 years of experience.

![Talent representation](assets/representation.webp)

The benchmark is 7.49% across the classified sample. Country and role filters help compare each group with that baseline.

![Pay equity](assets/pay-equity.webp)

The country comparison uses seven eligible markets. The role chart uses a separate grouping, so its percentages answer a different question.

![Career progression](assets/leadership.webp)

Management representation was 11.5% for LGBQ+ respondents and 14.2% for heterosexual respondents, a gap of 2.7 percentage points.

</details>

A global median suggested higher pay for LGBQ+ developers. In each of seven eligible countries, the comparison went the other way for people with 5–9 years of experience.

**Data** — Stack Overflow Developer Survey 2022 · 73,268 responses and a separate survey schema.

**Deliverables** — A Python notebook, summary tables and charts, a Power BI report and an executive presentation for a fictional technology employer.

### Tools and workflow

1. **Python · Jupyter Notebook** — We loaded the survey and schema with pandas.read_csv, inspected column types and missing values, checked duplicate rows and counted unique ResponseId values. We used the schema to interpret coded responses.
2. **pandas · Preparation** — We selected full-time professional developers and separated explicit survey responses into two groups. We converted years of coding experience to numeric values and used pd.cut to create four bands. For multiple job titles, str.split and explode created one row per role while preserving the respondent ID.
3. **pandas · Pay and representation** — We used groupby, median and unstack to compare annual compensation. Counting distinct IDs with nunique let us require at least 30 respondents per group in each market. A row-normalised crosstab gave the share of managers within each group.
4. **Seaborn & Matplotlib** — We sorted the pay gaps, plotted horizontal bars by market and role, and exported PNG charts. We also exported CSV tables so that the numbers behind each visual could be checked separately.
5. **Power BI & PowerPoint** — We prepared summary data in Python for a Power BI report covering representation, pay and management roles. We used Power BI to organise the analysis into four views: Executive Overview, Talent Representation, Pay Equity and Career Progression.

<details>
<summary>Inspect the Python calculations</summary>

Original notebook excerpt. The input contains paid respondents with 5–9 years of professional coding experience. The last line expresses the median difference as a percentage.

```python
median_by_country = df_5_9.groupby(["Country", "Sexuality_Group"])["ConvertedCompYearly"].median().unstack()
country_counts = df_5_9.groupby(["Country", "Sexuality_Group"])["ResponseId"].nunique().unstack(fill_value=0)
countries_valid = country_counts[(country_counts["Heterosexual"] >= 30) &(country_counts["LGBQ+"] >= 30)].index
median_by_country_all = median_by_country.loc[countries_valid]
salary_gap_all = ((median_by_country_all["LGBQ+"] /median_by_country_all["Heterosexual"]) - 1) * 100
```

</details>

**What we found** — In the 5–9 year experience band, the pooled LGBQ+ median was 9.1% higher. It was lower in all seven eligible countries. A pay review should compare similar jobs within each market.

**Limit** — Voluntary cross-sectional responses cannot establish discrimination or promotion rates.

[Page source](gayme-changing.html) · [Back to projects](#selected-projects)


<a id="nyc-taxi"></a>

## TechOf · NYC Taxi · Power BI

<details>
<summary>Power BI dashboards · 2 images</summary>

![Vendor dashboard](assets/demand.webp)

VeriFone accounts for 58.58% of trips with a known provider. Its share of all trips is 51.4% when unassigned trips are included.

![Driver dashboard](assets/fares.webp)

Sunday had the highest average charge per eligible trip. The hourly chart shows why that figure alone cannot identify the busiest shift.

</details>

The busiest hour was 3 pm. The highest average charge was around 4 am. The two dashboards answer different scheduling questions.

**Data** — NYC Taxi & Limousine Commission · May and June 2020 · 898,108 yellow taxi trip records across 61 days.

**Deliverables** — Two Power BI dashboards covering six business questions, plus a PowerPoint presentation with recommendations for operators and drivers.

### Tools and workflow

1. **Power BI · Data preparation** — We combined the two monthly trip files, linked lookup tables and checked field types and pickup dates. We kept records with missing vendor IDs in total demand but excluded them when comparing named providers.
2. **Power BI · Operator dashboard** — We grouped pickups by hour and divided each total by 61 to compare average daily demand. We ranked the five busiest hours and compared recorded trip volume by provider. Passenger counts served as a proxy for vehicle categories.
3. **Power BI · Driver dashboard** — We compared mean eligible charges by weekday and pickup hour using Final_Revenue. For recorded tips per mile, we divided total tips by total valid miles, so short trips did not receive the same weight as long trips.
4. **Power BI · Validation** — We inspected an unusually large Monday charge against distance and payment type. Recalculating after exclusions moved Sunday to first place. We kept the trip in the source data so it remained available for checks.
5. **PowerPoint · Recommendations** — We presented coverage and earnings separately. The afternoon peak informed capacity planning. The early-morning fare pattern prompted a follow-up question about waiting time and operating costs.

<details>
<summary>Inspect the Power BI calculations</summary>

Calculation logic in plain language. Each measure uses its own eligible records.

```text
Average pickups per day for an hour
= pickups during that hour across the period / 61

Average charge for a weekday
= sum of eligible charges / eligible trip count

Recorded tips per mile
= total recorded tips / total valid miles
```

</details>

**What we found** — The daily average peaked at 1,085 pickups between 3 and 4 pm. Removing invalid charges moved Sunday into first place at $17.79 per eligible trip.

**Limit** — The period coincided with the pandemic. Average trip charges exclude operating costs and time between trips.

[Page source](nyc-taxi.html) · [Back to projects](#selected-projects)


<a id="global-superstore"></a>

## TechOf · Global Superstore · Excel

<details>
<summary>Excel project summary · 1 image</summary>

![KPI summary · Presentation slide](assets/scorecard.png)

The team presentation shows sales, profit, cost and units after returns, alongside the six filters used in the Excel dashboard.

</details>

Order IDs repeat across markets. We built a two-field return match before comparing net sales, profit and volume.

**Data** — Global Superstore · 51,290 order lines, 1,173 returns records and a regional representative lookup table · 2011–2014.

**Deliverables** — An Excel workbook with source backups, calculated columns, six analysis sheets, a KPI scorecard and a dashboard.

### Tools and workflow

1. **Excel tables · Data preparation** — We retained backup sheets for Orders, People and Returns. We standardised United States to US, joined Order ID and Market with a separator, then checked for repeated keys with COUNTIF.
2. **Excel formulas · Return matching** — COUNTIF tested whether each order–market key appeared in Returns. IF set sales, profit and quantity to zero on matching lines. The original columns stayed available beside the adjusted values.
3. **VLOOKUP, YEAR & TEXT** — An exact-match VLOOKUP assigned a representative to each region. YEAR extracted the reporting year, while TEXT put a two-digit month before its name so the labels sort chronologically.
4. **IFERROR & nested IF** — We divided adjusted profit by adjusted sales and used IFERROR for zero sales. Nested IF rules assigned four profitability bands at 1%, 10% and 40%. A returned line falls into the lowest band, so that count also includes cancelled revenue.
5. **PivotTables & dashboard** — We compared units by market and product category, tracked monthly profit and annual sales, and reconciled the dashboard to the scorecard. Across four years, adjusted sales were 11.82 million, profit was 1.35 million and volume was 166,567 units.

<details>
<summary>Inspect the Excel calculations</summary>

Original workbook formulas for the combined key, return flag, adjusted sales and line margin, in that order.

```excel
=B2&"|"&M2
=IF(COUNTIF(Returns!$E$2:$E$1174,Z2)>0,"Yes","No")
=IF(AA2="Yes",0,T2)
=IFERROR(AC2/AB2,0)
```

</details>

**What we found** — Of 51,290 order lines, 3,043 matched returns. Net sales grew 90.2% from 2011 to 2014, but margin fell from 11.9% in 2013 to 11.4% in 2014.

**Limit** — A matched line is treated as fully returned. The share of matched lines is different from the share of orders returned.

[Page source](global-superstore.html) · [Back to projects](#selected-projects)


<a id="titanic"></a>

## TechOf · Titanic · Python

<details>
<summary>Charts from the Python notebook · 3 images</summary>

![Survival by sex](assets/survival.png)

The bars show counts. Dividing by each group’s size gives survival rates of 74.2% for women and 18.9% for men.

![Age distribution](assets/age.png)

The spikes near ages 27 and 29 partly reflect the median values used to fill missing ages.

![Correlation heatmap](assets/correlations.png)

The weak linear correlation between age and survival (−0.07) led us to examine age bands separately.

</details>

First-class survival exceeded third-class survival by 38.8 percentage points. The analysis also shows why the treatment of missing ages matters.

**Data** — TechOf Titanic course dataset · 891 passenger records, 12 original fields and 342 survivors.

**Deliverables** — A Jupyter notebook, exported distribution charts, a correlation heatmap and a presentation of findings and limitations.

### Tools and workflow

1. **Python · Jupyter Notebook** — We imported the CSV into pandas and inspected types with info(). We used isnull().sum() to count missing entries before choosing a treatment for each field.
2. **pandas · Cleaning** — We removed Cabin, filled missing ages with medians calculated separately for women and men, and replaced missing embarkation codes with the most common port. We reran the missing-value checks after each change.
3. **Python functions & pandas** — We wrote functions for age bands and port names and applied them to individual rows. Since Survived is coded 0 or 1, its mean within each group is the survival proportion. Multiplying by 100 converts it to a percentage.
4. **Seaborn · Distributions and correlations** — We plotted age distributions by sex and survival status with displot. We encoded sex as numeric indicators, calculated a Pearson correlation matrix with corr() and displayed the coefficients with heatmap().
5. **Matplotlib · Reporting** — We labelled the axes and legends, distinguished survivor counts from survival rates and saved charts at 300 dpi for the group presentation.

<details>
<summary>Inspect the Python calculations</summary>

Original notebook excerpt. The function labels each age before we group passengers and calculate percentages.

```python
def age_group(age):
    if age <= 12:
        return 'Children'
    elif age <= 17:
        return 'Teenagers'
    elif age < 60:
        return 'Adults'
    else:
        return 'Seniors'

gender_survival = df.groupby('Sex')['Survived'].mean() * 100
class_survival = df.groupby('Pclass')['Survived'].mean() * 100
df['AgeGroup'] = df['Age'].apply(age_group)
age_survival = df.groupby('AgeGroup')['Survived'].mean() * 100
```

</details>

**What we found** — Survival was 63.0% in first class and 24.2% in third. Because 177 ages were estimated, the age analysis needs a sensitivity check against passengers with recorded ages.

**Limit** — Survival differences are descriptive. Class, fare and demographic variables overlap.

[Page source](titanic.html) · [Back to projects](#selected-projects)


<a id="adventureworks"></a>

## TechOf · AdventureWorks · SQL Server

<details>
<summary>SQL analysis in the team presentation · 2 images</summary>

![Revenue and profit · Presentation slide](assets/monthly.png)

April 2012 recorded a loss despite positive sales. Plotting both measures together makes that month easy to spot.

![Seasonality · Presentation slide](assets/seasonality.png)

With the yearly monthly average set to 100, June reached 146.7 in 2012 and 139.8 in 2013.

</details>

June sales were roughly 43% above the monthly baseline. We built the index using only complete years and checked whether higher sales also meant higher margins.

**Data** — AdventureWorks 2022 sample database · May 2011 to June 2014 · 31,465 orders and 274,914 units.

**Deliverables** — T-SQL queries, monthly and annual KPI tables, seasonal indices and a team presentation on pricing and inventory.

### Tools and workflow

1. **T-SQL · Exploration and validation** — We sampled SalesOrderHeader, SalesOrderDetail, Product and ProductCostHistory with SELECT TOP. MIN and MAX established the order-date range. SUM with CASE WHEN flagged non-positive quantities, negative revenue and discount rates outside 0–100%.
2. **JOIN, LEFT JOIN & CASE** — We joined order headers to lines and products. For the overall KPIs we matched historical costs to the sale date and used the product’s standard cost if history was unavailable. Gross profit was line revenue less unit cost times quantity.
3. **CTEs · Seasonality** — We aggregated sales lines and order headers independently by year and month. We joined those monthly results, computed the mean month for each complete year, divided each month by that baseline and averaged the resulting indices by calendar month.
4. **GROUP BY & COUNT DISTINCT** — We grouped by product, customer and discount level. Counting distinct order IDs kept multi-line orders from inflating the totals. TOP and ORDER BY ranked customers and products by revenue for further review.
5. **NULLIF & ROUND** — We protected the margin calculation against zero revenue with NULLIF. We rounded the results for presentation and compared revenue rankings with margin percentages before recommending changes to discounts.

<details>
<summary>Inspect the SQL Server calculations</summary>

Original team query for the discount breakdown. This query uses the product table’s standard cost, while the overall KPI calculation also consults cost history.

```sql
SELECT
  sod.UnitPriceDiscount AS Desconto,
  COUNT(*) AS NumeroVendas,
  ROUND(SUM(sod.LineTotal)/1000000.0,2) AS Receita_Milhoes,
  ROUND(SUM(p.StandardCost * sod.OrderQty)/1000000.0,2) AS Custo_Milhoes,
  ROUND(SUM(sod.LineTotal - (p.StandardCost * sod.OrderQty))/1000000.0,2) AS Margem_Milhoes,
  ROUND((SUM(sod.LineTotal - (p.StandardCost * sod.OrderQty))/ SUM(sod.LineTotal)) * 100,2) AS
MargemPercentual
FROM Sales.SalesOrderDetail sod
JOIN Production.Product p
  ON sod.ProductID = p.ProductID
GROUP BY sod.UnitPriceDiscount
ORDER BY Desconto;
```

</details>

**What we found** — June revenue averaged about 43% above its monthly baseline in the two complete years. Sales with a 10% discount had a combined margin of −15.5%, warranting a review by product and customer.

**Limit** — Only 2012 and 2013 cover all twelve months. Discount groups contain different product mixes.

[Page source](adventureworks.html) · [Back to projects](#selected-projects)

