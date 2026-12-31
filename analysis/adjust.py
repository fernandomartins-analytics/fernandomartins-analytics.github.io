import pandas as pd,numpy as np,sys
d=pd.read_csv(sys.argv[1],low_memory=False)
d=d[d.Experience_YearsGroup=='5-9'].copy()
d['valid']=d.ConvertedCompYearly.gt(0)
print(d.groupby('Sexuality_Group').valid.agg(['mean','size']))
d=d[d.valid]
c=d.groupby(['Country','Sexuality_Group']).size().unstack(fill_value=0)
d=d[d.Country.isin(c.index[c.min(axis=1)>=30])].copy()
assert len(d)==4726
d['group']=d.Sexuality_Group.eq('LGBQ+').astype(float)
d['management']=d.ICorPM.fillna('Unknown')
x=pd.get_dummies(d[['group','Country','YearsCodePro_num','management']],columns=['Country','YearsCodePro_num','management'],drop_first=True,dtype=float)
x.insert(0,'constant',1.)
b=np.linalg.lstsq(x,np.log(d.ConvertedCompYearly),rcond=None)[0]
print('Adjusted geometric mean difference (%)',100*np.expm1(b[1]))
