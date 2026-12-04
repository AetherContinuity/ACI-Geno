"""Transparent empirical ranking; validation is not truth or information gain."""
from dataclasses import replace
from planner import plan

def learned_plan(picture, capabilities, experience, budget, *, pending=(), enabled_sources=()):
    adjusted=[]
    scores={}
    for c in capabilities:
        e=experience.get(c.source,dict(attempts=0,validated=0,failed=0))
        n,v,f=(e[k] for k in ("attempts","validated","failed"))
        if any(type(x) is not int or x<0 for x in (n,v,f)) or n!=v+f:
            raise ValueError("invalid experience")
        # Beta(1,1) smoothing; retain exploration floor and original priority.
        reliability=(v+1)/(n+2)
        priority=c.priority*1000+round(100*reliability/c.cost)
        adjusted.append(replace(c,priority=priority))
        scores[c.id]=dict(attempts=n,validation_estimate=reliability,
                          original_priority=c.priority,ranking_priority=priority)
    result=plan(picture,adjusted,budget,pending=pending,enabled_sources=enabled_sources)
    return dict(result,scores=scores)
