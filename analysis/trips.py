import pandas as pd,sys
df=pd.concat([pd.read_csv(x,low_memory=False) for x in sys.argv[1:]],ignore_index=True)
print('raw',len(df),'duplicates',df.duplicated().sum())
a=pd.to_datetime(df.tpep_pickup_datetime)
print('in scope',((a>='2020-05-01')&(a<'2020-07-01')).sum())
df['minutes']=(pd.to_datetime(df.tpep_dropoff_datetime)-a).dt.total_seconds()/60
df['hour']=a.dt.hour
d=df[(a>='2020-05-01')&(a<'2020-07-01')&(df.minutes>0)&(df.minutes<=180)&df.trip_distance.between(.01,100)&df.total_amount.between(.01,1000)]
print(len(d),d.total_amount.sum()*60/d.minutes.sum(),d.minutes.mean(),d.trip_distance.mean())
g=d.groupby(['PULocationID','hour']).agg(n=('hour','size'),minutes=('minutes','sum'),charges=('total_amount','sum'),miles=('trip_distance','sum')).reset_index()
print(g.nlargest(3,'n'))
g[g.n>=100].round(2).to_json('zones.json',orient='records')
