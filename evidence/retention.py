"""Synthetic workforce example. Run with Python 3.9+ from any directory."""
import sqlite3,random,datetime as dt
rng=random.Random(42)
db=sqlite3.connect(':memory:')
db.execute('create table staff(id integer primary key, hired date, left_on date, check(left_on is null or left_on>hired))')
start=dt.date(2025,1,1)
for i in range(600):
    hire=start+dt.timedelta(days=rng.randrange(-1400,365))
    leave=hire+dt.timedelta(days=rng.randint(1,1800))
    db.execute('insert into staff values(?,?,?)',(i,hire.isoformat(),leave.isoformat() if leave.year==2025 else None))
# Headcount just before each boundary. An exit takes effect on its recorded date.
sql="""
WITH RECURSIVE m(d) AS (
 SELECT '2025-01-01' UNION ALL SELECT date(d,'+1 month') FROM m WHERE d<'2025-12-01'
), counts AS (
 SELECT d, sum(hired<d and coalesce(left_on,'9999')>=d) opening,
 sum(hired>=d and hired<date(d,'+1 month')) hires,
 sum(coalesce(left_on>=d and left_on<date(d,'+1 month'),0)) exits
 FROM m CROSS JOIN staff GROUP BY d
), totals AS (SELECT *, opening+hires-exits closing FROM counts)
SELECT *, lag(closing) over(order by d) previous_close,
 round(200.0*exits/nullif(opening+closing,0),2) turnover_pct
FROM totals ORDER BY d
"""
rows=db.execute(sql).fetchall()
assert len(rows)==12 and all(r[1]==r[5] for r in rows[1:])
assert rows[-1][4]==db.execute('select count(*) from staff where left_on is null').fetchone()[0]
n,kept=db.execute("select count(*),sum(left_on is null) from staff where hired<'2025-01-01'").fetchone()
print('month opening hires exits closing prior_close turnover_pct')
for row in rows: print(*row)
print('Opening cohort retained:',kept,'of',n,round(100*kept/n,1),'%')
