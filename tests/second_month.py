"""A second program for one month, to compare with. NOT a part of the simulator, and never to be copied into it.

Written from the text of the rules by the economy reviewer of sprint 2, before the engine existed, and short rather
than readable. Changed afterwards in five places, each after a difference was understood: expected demand moves before
the wanted stock is used; the buffer counts materials bought; owners wait while machines are missing; materials that
ran out are not counted as less than nothing; the two conditions for a loan, tried amount by amount. It does not know: goods that are short, needs that
cannot be paid, income support, and losses of earlier months.
"""

import copy
import math
from collections import defaultdict

M=10000; G=1000
r=lambda x:int(math.floor(x+0.5))
lo=lambda x:(lambda y:math.log(y/(1-y)))(min(.99,max(.01,x)))
class W: pass
def init(e,s,st,exact=False):
    w=W(); w.e,w.s=e,s; w.P=list(e.professions); w.Q=list(e.products)
    w.M,w.G,w.r=(1,1,(lambda x:x)) if exact else (M,G,r)
    R=w.r
    w.going={p:float(e.professions[p].beginner_wage) for p in w.P}
    w.work={g:{p:e.products[g].work.get(p,0)*st.recipe_scale[p] for p in w.P} for g in w.Q}
    w.lvl=1.5; w.jobs={g:dict(st.firm_jobs[g]) for g in w.Q}
    w.jobs['gov']={p:float(e.government.jobs.get(p,0)) for p in w.P}; w.jobs['bank']={p:float(e.bank.jobs.get(p,0)) for p in w.P}
    w.fixed=copy.deepcopy({k:w.jobs[k] for k in('gov','bank')})
    w.people={p:float(e.everybody.people[p]) for p in w.P}
    w.t0=dict(st.tightness); w.t=dict(st.tightness); w.sm=dict(st.tightness); w.us=dict(st.tightness); w.sf=dict(st.share_filled)
    w.lastfill=dict(st.share_filled)
    w.price=dict(st.price); w.p0=dict(st.price); w.margin={g:e.products[g].first_margin for g in w.Q}; w.short={g:0. for g in w.Q}
    w.exp=dict(st.made); w.dem=dict(st.made)
    w.stock={g:R(s['wanted_stock']*st.made[g]*w.G) for g in w.Q}; w.stockv={g:R(st.firms[g]['goods in stock']*w.M) for g in w.Q}
    w.mat={g:{h:R((1+s['spare'])*st.made[g]*a*w.G) for h,a in e.products[g].materials.items()} for g in w.Q}
    w.matv={g:{h:R(x/w.G*st.price[h]*w.M) for h,x in w.mat[g].items()} for g in w.Q}
    w.mk=e.machines_are_made_of
    w.mach={g:R(e.products[g].machines*(1+s['spare'])*st.made[g]*w.G) for g in w.Q}; w.machv={g:R(st.firms[g]['machines']*w.M) for g in w.Q}
    w.cash={g:R(st.firms[g]['cash']*w.M) for g in w.Q}; w.loan={g:R(st.firms[g]['loans']*w.M) for g in w.Q}
    w.H=R(st.balance['deposits']['households']*w.M); w.asset=R((st.balance['deposits']['households']-st.household_savings)*w.M)
    w.debt=R(st.balance['government_debt']['bank']*w.M); w.goal=w.debt
    w.rate=dict(st.tax_rates); w.rate0=dict(st.tax_rates)
    a=e.everybody; w.norm={g:e.products[g].normal.adult*sum(w.people.values())+e.products[g].normal.child*a.children_in_total for g in w.Q}
    w.allow=R(s['child_allowance']*sum(e.products[g].necessity*e.products[g].normal.child*w.p0[g] for g in w.Q)*a.children_in_total*(1+w.rate['purchases'])*w.M)
    w.comp=.5; return w
def may(w,g,want,sales,c0,machv):
    """The largest part of `want` for which both conditions of REQ-50 hold."""
    s=w.s; i=(s['base_rate']+s['loan_spread'])/12; normal=s['loan_share']*machv; others=sum(w.loan.values())
    def fine(x):
        L=w.loan[g]+x
        return i*L+max(0,(L-normal)/24)<=s['debt_service_limit']*sales and c0>=s['bank_minimum']*(others+x)
    if fine(want): return want
    low,high=0,want
    while high-low>1:
        mid=(low+high)//2
        low,high=(mid,high) if fine(mid) else (low,mid)
    return low
def cap(w): return sum(w.loan.values())+w.debt-w.H-sum(w.cash.values())
def month(w,flags=(),change=None):
    e,s,R,P,Q=w.e,w.s,w.r,w.P,w.Q; f=defaultdict(lambda:defaultdict(int)); info={}
    c0=cap(w); start_cash=dict(w.cash); start_loan=dict(w.loan); H0=w.H; D0=w.debt; mach0=dict(w.mach); machv0=dict(w.machv)
    def pay(why,a,b,x):
        x=int(x) if w.M>1 else x
        for who,y in((a,-x),(b,x)):
            f[why][who if who not in Q else 'firms']+=y
            if who in Q: w.cash[who]+=y
            elif who=='hh': w.H+=y
            elif who=='gov': w.debt-=y
    oldwork=copy.deepcopy(w.work)
    if change: change(w)
    # 2
    lastp=dict(w.price); plan={}; buy={}; cost={}
    for g in Q:
        pr=e.products[g]
        other=sum(a*lastp[h] for h,a in pr.materials.items())+pr.machines*(1+s['spare'])*s['machine_wear']*lastp[w.mk]
        cost[g]=sum(w.work[g][p]*w.going[p] for p in P)+other
        kept=(1-w.comp)*sum((oldwork[g][p]-w.work[g][p])*w.going[p] for p in P)
        w.margin[g]=(cost[g]+kept)*(1+w.margin[g])/cost[g]-1
        ex=w.margin[g]-pr.first_margin-s['room']
        if ex>0: w.margin[g]-=s['press']*ex
        w.exp[g]+=s['demand_speed']*(w.dem[g]-w.exp[g])
        gap=w.stock[g]/w.G/(s['wanted_stock']*w.exp[g])-1; w.short[g]*=1-1/s['fade']
        if gap<-.05:w.short[g]+=s['shortage_step']*min(1,-gap)
        if gap>.05:w.short[g]-=s['surplus_step']*min(1,gap)
        w.short[g]=max(w.short[g],s['lowest_margin']-w.margin[g])
        plan[g]=R((w.exp[g]+s['stock_correction']*(s['wanted_stock']*w.exp[g]-w.stock[g]/w.G))*w.G)
        need=pr.machines*w.exp[g]; m=w.mach[g]/w.G; wear=s['machine_wear']*m
        x=s['build_speed']*(need*(1+s['spare'])-m)
        if m<need: x=max(x,min(s['repair_speed']*(need-m),s['growth_limit']*m))
        buy[g]=max(0,R((wear+x)*w.G))
    for g in Q: w.price[g]=cost[g]*(1+w.margin[g]+w.short[g])
    # 3
    left=dict(); info['dismiss']={}
    for p in P:
        w.sm[p]+=s['smoothing']*(w.t[p]-w.sm[p]); S=w.t0[p]*(1-w.t0[p])
        ch=s['wage_speed']*S*(lo(w.sm[p])-lo(w.us[p])); ch=max(-s['wage_limit'],min(s['wage_limit'],ch)); w.going[p]*=1+ch
        w.us[p]+=(s['hold']*w.t0[p]+(1-s['hold'])*w.sm[p]-w.us[p])/s['habit']
        w.sf[p]=max(.05,w.sf[p]+.2*(w.lastfill[p]-w.sf[p]))
        q=s['quit_rate']*(s['quit_floor']+(1-s['quit_floor'])*min(1.5,w.t[p]/w.t0[p]))
        miss={};tot=0
        for k in w.jobs:
            j0=w.jobs[k][p]; w.jobs[k][p]=j=j0*(1-q)
            need=w.fixed[k][p] if k in w.fixed else min(plan[k]/w.G,w.mach[k]/w.G/e.products[k].machines)*w.work[k][p]/w.lvl
            if need<j: d=min(j-need,s['max_share']*j0); w.jobs[k][p]-=d; info['dismiss'][k,p]=d; miss[k]=0
            else: miss[k]=need-j
        looking=w.people[p]-sum(w.jobs[k][p] for k in w.jobs)
        ads={k:min(m/w.sf[p],s['advert_cap']*m) for k,m in miss.items()}; V=sum(ads.values())
        filled=V*-math.expm1(-s['match_chance']*looking/V) if V else 0; w.lastfill[p]=filled/V if V else w.lastfill[p]
        for k in miss: w.jobs[k][p]+=min(miss[k],ads[k]*w.lastfill[p])
        w.t[p]=V/(V+looking); info[p]=(V,looking,sum(miss.values()))
    unemp={p:w.people[p]-sum(w.jobs[k][p] for k in w.jobs) for p in P}
    wagebill={k:{p:R(w.jobs[k][p]*w.lvl*w.going[p]*w.M) for p in P} for k in w.jobs}
    # 4
    matneed={g:{h:max(0,R(a*plan[g]*(1+s['spare']))-max(0,w.mat[g][h]-R(a*plan[g]))) for h,a in e.products[g].materials.items()} for g in Q}
    info['borrow']={}
    for g in Q:
        need=sum(wagebill[g].values())+sum(w.price[h]*x/w.G*w.M for h,x in matneed[g].items())+w.price[w.mk]*buy[g]/w.G*w.M
        b=max(0,R(need-w.cash[g])); full=b; b=may(w,g,b,w.lastsales[g],c0,w.machv[g]) if b else 0; info['short']=info.get('short') or b<full; info['borrow'][g]=b/w.M
        if b: w.loan[g]+=b; w.cash[g]+=b; f['New loans']['firms']+=b; f['New loans']['bank']-=b
    # 5
    made={};wearv={};matused={}
    for g in Q:
        pr=e.products[g]
        made[g]=min([plan[g],R(w.mach[g]/pr.machines)]+[R(w.jobs[g][p]*w.lvl/w.work[g][p]*w.G) for p in P if w.work[g][p]]+[R(w.mat[g][h]/a) for h,a in pr.materials.items()])
        v=0
        for h,a in pr.materials.items():
            u=R(a*made[g]); val=R(w.matv[g][h]*u/w.mat[g][h]); w.mat[g][h]-=u; w.matv[g][h]-=val; v+=val
        matused[g]=v
        wm=R(s['machine_wear']*w.mach[g]); wearv[g]=R(w.machv[g]*wm/w.mach[g])
        w.stock[g]+=made[g]; 
    stockv0=dict(w.stockv)
    for g in Q: w.stockv[g]+=sum(wagebill[g].values())+matused[g]+wearv[g]
    # 6
    wallet0=w.H; newasset=0; wagesin=0; rt=w.rate
    for k in w.jobs:
        for p in P: pay('wages',k,'hh',wagebill[k][p]); wagesin+=wagebill[k][p]
    wt=R(rt['wages']*wagesin); pay('tax wages','hh','gov',wt)
    ben=R(s['unemployment_benefit']*sum(unemp[p]*w.lvl*w.going[p] for p in P)*w.M); pay('benefit','gov','hh',ben); pay('allowance','gov','hh',w.allow)
    od=max(0,s['base_rate']-s['deposit_spread'])/12; ol=(s['base_rate']+s['loan_spread'])/12; ob=s['base_rate']/12
    idep={}
    for g in Q: idep[g]=R(od*(w.cash[g] if 'interest_on_wallet_now' in flags else start_cash[g])); pay('int dep','bank',g,idep[g])
    ih=R(od*(w.H if 'interest_on_wallet_now' in flags else H0)); pay('int dep','bank','hh',ih); ti=R(rt['income_from_assets']*ih); pay('tax assets','hh','gov',ti); newasset+=ih-ti
    igov=R(ob*D0); pay('int gov','gov','bank',igov)
    # 7/8
    income=wagesin-wt+ben+w.allow+w.asset
    savings=wallet0-w.asset + (newasset if 'interest_in_savings' in flags else 0)
    tx=1+rt['purchases']; pr=e.products
    nu={g:pr[g].necessity*w.norm[g] for g in Q}; needs=sum(nu[g]*w.price[g] for g in Q)*tx*w.M; sur=income-needs; td=e.everybody.tendency_to_spend.average
    extras=max(0,s['use_of_savings']*savings+(td*sur if sur>=0 else sur))
    wt_={g:(1-pr[g].necessity)*w.norm[g]*(w.price[g]/w.p0[g])**-pr[g].reaction_to_price for g in Q}; z=sum(wt_[g]*w.price[g] for g in Q)*tx*w.M
    info.update(income=income/w.M,needs=needs/w.M,savings=savings/w.M,extras=extras/w.M)
    dem=defaultdict(int); sales=defaultdict(int)
    def sell(g,to,units,why):
        amt=R(w.price[g]*units/w.G*w.M); dem[g]+=units
        v=R(w.stockv[g]*units/w.stock[g]); assert units<=w.stock[g]; w.stock[g]-=units; w.stockv[g]-=v
        if 'own_at_cost' in flags and to==g: amt=v
        pay(why,to,g,amt); sales[g]+=amt; return amt
    sp=0
    for g in Q: sp+=sell(g,'hh',R((nu[g]+wt_[g]*extras/z)*w.G),'purchases hh')
    pay('tax purchases','hh','gov',R(rt['purchases']*sp))
    for g in Q: sell(g,'gov',R(e.government.buys.get(g,0)*w.G),'purchases gov')
    matspent=defaultdict(int)
    for g in Q:
        for h,x in matneed[g].items(): a=sell(h,g,x,'materials'); w.mat[g][h]+=x; w.matv[g][h]+=a; matspent[g]+=a
        a=sell(w.mk,g,buy[g],'machines'); w.mach[g]+=buy[g]; w.machv[g]+=a
    info['demand']={g:dem[g]/w.G for g in Q}; w.dem={g:dem[g]/w.G for g in Q}
    # 10
    info['profit']={}; nd={}; w.lastsales=dict(sales)
    for g in Q:
        il=R(ol*start_loan[g]); pay('int loans',g,'bank',il)
        pf=sales[g]+w.stockv[g]-stockv0[g]+idep[g]-sum(wagebill[g].values())-matused[g]-wearv[g]-il; info['profit'][g]=pf/w.M
        t=R(rt['profits']*max(0,pf)); pay('tax profits',g,'gov',t)
        tv=w.machv[g] if 'loan_after_purchase' in flags else machv0[g]
        d=R((s['loan_share']*tv-w.loan[g])/24); full=d; d=may(w,g,d,sales[g],c0,machv0[g]) if d>0 else d; info['renewed less']=info.get('renewed less') or d<full; w.loan[g]+=d; w.cash[g]+=d; f['New loans']['firms']+=d; f['New loans']['bank']-=d
        costs=sum(wagebill[g].values())+(matspent[g])
        nd[g]=R(max(0,s['payout']*max(0,pf-t))+max(0,.1*(w.cash[g]-s['cash_buffer']*costs)))
        gone=e.products[g].machines*w.exp[g]*w.G; lack=gone-(w.mach[g]-R(s['machine_wear']*mach0[g]))
        if gone and lack/gone>.02: nd[g]=R(max(0,.1*(w.cash[g]-s['cash_buffer']*(sum(wagebill[g].values())+matspent[g])-lack/w.G*w.price[w.mk]*w.M)))
    dv=0
    for g in Q: pay('dividends',g,'hh',nd[g]); dv+=nd[g]
    bp=f['int loans']['bank']+igov+f['int dep']['bank']-sum(wagebill['bank'].values()); info['bankprofit']=bp/w.M; bt=R(rt['profits']*max(0,bp)); pay('tax profits','bank','gov',bt)
    ex=cap(w)-(0 if 'bank_incl' in flags else bp-bt)-(s['bank_minimum']+s['bank_target'])*sum(w.loan.values()); bd=R(max(0,bp-bt+.1*max(0,ex))); pay('dividends','bank','hh',bd); dv+=bd
    ta=R(rt['income_from_assets']*dv); pay('tax assets','hh','gov',ta); newasset+=dv-ta; w.asset=newasset
    # 11
    for k in rt: tg=min(.7,max(0,w.rate0[k]*(1+s['debt_strength']*(w.debt-w.goal)/w.goal))); rt[k]+=s['tax_speed']*(tg-rt[k])
    # 12
    for g in Q:
        base=w.mach[g] if 'wear_on_new' in flags else mach0[g]
        u=R(s['machine_wear']*base); v=R(w.machv[g]*u/w.mach[g]) if 'wear_on_new' in flags else wearv[g]; w.mach[g]-=u; w.machv[g]-=v
    for k,row in f.items(): assert abs(sum(row.values()))<(1 if w.M>1 else 1e-6),(k,dict(row))
    info['unemp']=unemp; info['debtchg']=(w.debt-D0)/w.M
    return f,info
