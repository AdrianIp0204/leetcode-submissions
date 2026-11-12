def nth_highest_salary(employee: pd.DataFrame, N: int) -> pd.DataFrame:
    employee = employee['salary'].drop_duplicates()
    if len(employee) < N:
        return pd.DataFrame({f'getNthHighestSalary({N})':[None]})
    return employee.to_frame(name=f'getNthHighestSalary({N})').sort_values(by=f'getNthHighestSalary({N})',ascending=False).iloc[[N-1]]
