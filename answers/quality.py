def problems(row):
    errors = []
    if row["severity"] not in ("sev1", "sev2", "sev3"):
        errors.append("等级非法")
    if row["status"] not in ("open", "closed"):
        errors.append("状态非法")
    for field in ("minutes_open", "impact"):
        if not row[field].isdecimal():
            errors.append(field + " 必须是非负整数")
    return errors

if __name__ == "__main__":
    sample = {"severity":"sev9", "status":"open", "minutes_open":"", "impact":"2"}
    print(problems(sample))
