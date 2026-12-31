#!/usr/bin/env python3
"""Exploratory extension to the GaYme Changing Business team project.
Not part of the original TechOf coursework. Input: original 37,498-record cleaned CSV.
Produces aggregate counts, medians and descriptive bootstrap percentile intervals only.
"""
from pathlib import Path
import argparse
import hashlib
import numpy as np
import pandas as pd

FIELDS=['ResponseId','Country','ConvertedCompYearly','Sexuality_Group','Experience_YearsGroup']
GROUPS=['LGBQ+','Heterosexual']

def sample_medians(values, n, rng, batch=128):
    arr=np.asarray(values,dtype=float)
    out=np.empty(n)
    for first in range(0,n,batch):
        last=min(n,first+batch)
        idx=rng.integers(0,len(arr),size=(last-first,len(arr)))
        out[first:last]=np.median(arr[idx],axis=1)
    return out

def describe(label,frame,n,seed):
    rng=np.random.default_rng(seed)
    x=frame.loc[frame.Sexuality_Group==GROUPS[0],'ConvertedCompYearly'].to_numpy()
    y=frame.loc[frame.Sexuality_Group==GROUPS[1],'ConvertedCompYearly'].to_numpy()
    a,b=np.median(x),np.median(y)
    bx=sample_medians(x,n,rng); by=sample_medians(y,n,rng)
    ratio=(bx/by-1)*100
    ci=lambda u:np.quantile(u,[.025,.975])
    lx,hx=ci(bx);ly,hy=ci(by);lr,hr=ci(ratio)
    return dict(scope=label,lgbq_n=len(x),heterosexual_n=len(y),lgbq_median_usd=a,heterosexual_median_usd=b,median_gap_pct=(a/b-1)*100,lgbq_median_ci_low=lx,lgbq_median_ci_high=hx,heterosexual_median_ci_low=ly,heterosexual_median_ci_high=hy,gap_ci_low_pct=lr,gap_ci_high_pct=hr)

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('csv',type=Path);parser.add_argument('--out',type=Path,default=Path('gayme_pay_followup_results.csv'))
    parser.add_argument('--resamples',type=int,default=10000);parser.add_argument('--seed',type=int,default=20261230)
    args=parser.parse_args(); assert args.resamples>=1000
    d=pd.read_csv(args.csv,usecols=FIELDS,low_memory=False)
    assert len(d)==37498, 'Unexpected classified sample size; check input (synthetic or alternate file?)'
    assert d.ResponseId.notna().all() and d.ResponseId.is_unique,'Expected one row per respondent'
    d=d[d.Sexuality_Group.isin(GROUPS)].copy()
    valid=d[d.ConvertedCompYearly.notna()&(d.ConvertedCompYearly>0)]
    band=valid[valid.Experience_YearsGroup=='5-9'].copy()
    counts=band.groupby(['Country','Sexuality_Group'])['ResponseId'].nunique().unstack(fill_value=0)
    eligible=counts.index[(counts.reindex(columns=GROUPS,fill_value=0)>=30).all(axis=1)]
    same=band[band.Country.isin(eligible)]
    assert len(valid)==28722 and len(band)==8593 and len(eligible)==7,'Input disagrees with original case-study denominator'
    # Match the original comparison; bootstrap independent observations within each group and scope.
    result=[describe('All countries (original pooled)',band,args.resamples,args.seed),describe('Seven eligible countries (restricted pooled)',same,args.resamples,args.seed+1)]
    result.extend(describe(k,same[same.Country==k],args.resamples,args.seed+i+2) for i,k in enumerate(sorted(eligible)))
    out=pd.DataFrame(result);out.to_csv(args.out,index=False,float_format='%.4f')
    assert round(out.iloc[0].lgbq_median_usd)==75384 and round(out.iloc[0].heterosexual_median_usd)==69102,'Unexpected original medians'
    print(f'Input rows=37498 valid pay={len(valid)} 5–9 cohort={len(band)} same-country pool={len(same)}; eligible country count={len(eligible)}')
    print('Source SHA256',hashlib.sha256(args.csv.read_bytes()).hexdigest())
    print(f'Bootstrap resamples={args.resamples}, seed={args.seed}; empirical percentile 95% intervals; all salary amounts in annual USD.')
    print(out.to_string(index=False,float_format=lambda x:f'{x:,.2f}'))
    print('Descriptive voluntary cross-sectional survey; not a controlled pay-equity analysis or representative confidence intervals. Restriction does not equalise country composition.')

if __name__=='__main__':main()
