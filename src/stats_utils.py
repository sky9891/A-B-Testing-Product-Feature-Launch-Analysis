from statsmodels.stats.proportion import proportions_ztest
import pandas as pd

def calculate_p_value(df: pd.DataFrame) -> float:
    """
    Calculates the p-value for a two-sample z-test for proportions.
    Assumes H1: Treatment > Control.
    """
    results = df.groupby('group')['converted'].agg(['sum', 'count'])
    
    conv_control = results.loc['control', 'sum']
    conv_treatment = results.loc['treatment', 'sum']
    n_control = results.loc['control', 'count']
    n_treatment = results.loc['treatment', 'count']

    z_stat, p_val = proportions_ztest(
        [conv_treatment, conv_control], 
        [n_treatment, n_control], 
        alternative='larger'
    )
    return p_val
