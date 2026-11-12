def nth_highest_salary(employee: pd.DataFrame, N: int) -> pd.DataFrame:
    employee.drop_duplicates(subset=['salary'])
    if len(employee) < N:
        return pd.DataFrame({f'getNthHighestSalary({N})':[None]})
    return employee.iloc[[N-1]].drop(columns=['id']).rename(columns={'salary':f'getNthHighestSalary({N})'})
