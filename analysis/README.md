# Reproduce the analyses
These AI-assisted extensions are separate from the original TechOf group projects. Run scripts in this directory with Python 3.12, pandas 2.2, NumPy and openpyxl. Inputs stay local. The notebooks under ../evidence are code-only copies. Run them in a private working folder with Jupyter, matplotlib, pandas, NumPy and seaborn. Never commit respondent records.

## GaYme
Use survey_results_public.csv and survey_results_schema.csv from the 2022 Stack Overflow Developer Survey in the team notebook. Use its classified export for the two commands below. The analysis starts with 37,498 classified records. The scripts were tested on that export.
```
python pay.py gayme_changing_cleaned.csv
python adjust.py gayme_changing_cleaned.csv
```
The second script fits log annual pay on group, country, exact coding years and management status with reference categories. It estimates a conditional geometric mean ratio. Bootstrap intervals in the first script refer to unadjusted median gaps only. Pay is nominal USD. Survey participation, missing responses and role differences constrain comparisons. Import the export as Pay. Use Measures.dax with Country and Experience_YearsGroup filters. Do not expose individual records. Suppress groups under 30.

## Operations
```
python trips.py yellow_tripdata_2020-05.csv yellow_tripdata_2020-06.csv
python retail.py Global_Superstore_Final.xlsx
```
Trips uses NYC TLC source columns. One duplicate-looking row is retained because there is no unique ride ID. Output zones.json includes zone-hour cells with at least 100 valid trips. Apply Trips.pq to the two monthly exports. Use separate dimensions for pickup zone and hour with one-to-many relationships into Trips. Daily pickups uses the fixed 61-day period. Compare the whole period to 865,281 screened trips. Charges include extras and do not measure net earnings.

Retail uses the course workbook. Before refresh, maintain the normalised market mapping and concatenated keys in the two raw tables. Import Orders.pq as OrdersNet, load it to the Excel data model and use Refresh All after updating the raw tables. In Power Pivot define:
```
Margin := DIVIDE(SUM(OrdersNet[KeptProfit]),SUM(OrdersNet[KeptSales]))
Order return rate := DIVIDE(CALCULATE(DISTINCTCOUNT(OrdersNet[Order-Market Key]),OrdersNet[ReturnedFlag]=TRUE()),DISTINCTCOUNT(OrdersNet[Order-Market Key]))
```
Use Region and Category on rows. For an Excel 365 check with region in A2, category in B2 and a lookup key in C2:
```
=SUMIFS(OrdersNet[KeptSales],OrdersNet[Region],A2,OrdersNet[Category],B2)
=XLOOKUP(C2,ReturnsRaw[Return Match Key],ReturnsRaw[Returned],"No")
=LET(net,SUM(OrdersNet[KeptSales]),IF(net=0,"n.a.",SUM(OrdersNet[KeptProfit])/net))
```
Verify 3,043 returned lines and 1,173 returned market-order keys. Currency and return handling costs are unverified. Only the Python recalculation was executed. Power Query, DAX and Excel examples require native validation.

## AdventureWorks
Run sales.sql in SSMS against AdventureWorks2022. Check currency mapping and fallback counts before interpreting margins. A line must match at most one dated cost. ABC classes use cumulative revenue before each customer at 80% and 95%. Review logical reads and CPU time in Messages. Exclude partial months from trend decisions. The new SQL has not been run against the original database. The charts show the original team analysis.

## Titanic
Run the code-only notebook with Final+project+-+Titanic.csv. Treat imputed age patterns as exploratory. Check 891 passengers and 342 survivors.
