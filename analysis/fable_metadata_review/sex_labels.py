"""Standardise reported-sex labels without inferring missing values."""
import pandas as pd

def harmonise_sex(values):
    raw=values.astype('string').str.strip().str.casefold()
    missing=raw.isna()|raw.isin(['','nan','none','na','n/a','missing','unknown','not stated'])
    mapped=raw.map({'f':'Female','female':'Female','m':'Male','male':'Male'})
    unexpected=raw[~missing & mapped.isna()].unique().tolist()
    if unexpected:raise ValueError(f'Unrecognised reported-sex labels: {unexpected}')
    return mapped.where(~missing,'Missing')
