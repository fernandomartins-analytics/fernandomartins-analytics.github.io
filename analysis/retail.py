import pandas as pd,sys
d=pd.read_excel(sys.argv[1],sheet_name='Orders',usecols=['Order ID','Market','Region','Category','Sales','Discount','Profit','Returned','Order-Market Key'])
r=pd.read_excel(sys.argv[1],sheet_name='Returns')
k=d['Order-Market Key']
returned=k.isin(r['Return Match Key'].dropna())
assert returned.equals(d.Returned.eq('Yes'))
net=d[~returned]
print(len(d),returned.sum(),k.nunique(),k[returned].nunique(),(net.Profit<0).sum())
print(net.Sales.sum(),net.Profit.sum())
g=net.groupby(['Region','Category']).agg(lines=('Sales','size'),profit=('Profit','sum'),sales=('Sales','sum'),discount=('Discount','mean'))
g['margin']=g.profit/g.sales.where(g.sales!=0)
print(g.sort_values('margin').head())
g.reset_index().to_json('retail.json',orient='records')
