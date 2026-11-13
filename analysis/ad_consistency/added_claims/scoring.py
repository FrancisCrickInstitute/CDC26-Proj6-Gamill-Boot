"""Targeted claim checks use nominal P; FDR remains a separate result field."""
import math

def score(effect,pvalue,direction,alpha=.05):
 try:effect=float(effect);pvalue=float(pvalue)
 except (ValueError,TypeError):return 'not_testable'
 if not math.isfinite(effect) or not math.isfinite(pvalue):return 'not_testable'
 if not 0<=pvalue<=1:raise ValueError('P must be between zero and one')
 if direction not in ['up','down']:raise ValueError('Unknown expected direction')
 if effect==0:return 'no_direction'
 same=effect>0 if direction=='up' else effect<0
 if same:return 'supported_nominal' if pvalue<alpha else 'direction_only'
 return 'opposite_nominal' if pvalue<alpha else 'opposite_uncertain'
