import pandas as pd
import numpy as np


def clean_agent_data(txns, agents):
    """
    Clean mobile money transaction data and merge agent details.

    Returns:
        clean_df: Cleaned transaction DataFrame.
        log: DataFrame recording the cleaning actions.
    """

    clean = txns.copy()
    log = []

    # 1. Remove duplicate transactions
    before = len(clean)
    clean = clean.drop_duplicates(subset="txn_id", keep="first").copy()

    log.append({
        "issue": "Duplicate transactions removed",
        "dimension": "Uniqueness",
        "column": "txn_id",
        "rows_affected": before - len(clean)
    })

    # 2. Standardise transaction types
    before = clean["txn_type"].nunique()

    clean["txn_type"] = (
        clean["txn_type"]
        .astype("string")
        .str.strip()
        .str.lower()
        .map({
            "deposit": "Deposit",
            "withdrawal": "Withdrawal"
        })
    )

    log.append({
        "issue": "Transaction types standardised",
        "dimension": "Consistency",
        "column": "txn_type",
        "rows_affected": before
    })

    # 3. Convert amounts to numeric
    clean["amount"] = pd.to_numeric(clean["amount"], errors="coerce")

    missing_amounts = clean["amount"].isna().sum()

    log.append({
        "issue": "Missing or invalid amounts",
        "dimension": "Completeness",
        "column": "amount",
        "rows_affected": missing_amounts
    })

    # Impute missing amounts using the median
    clean["amount_imputed"] = clean["amount"].isna()

    median_amount = clean["amount"].median()
    clean["amount"] = clean["amount"].fillna(median_amount)

    # 4. Flag unusually high or low amounts using IQR
    q1 = clean["amount"].quantile(0.25)
    q3 = clean["amount"].quantile(0.75)
    iqr = q3 - q1

    lower_limit = q1 - 1.5 * iqr
    upper_limit = q3 + 1.5 * iqr

    clean["is_outlier"] = (
        (clean["amount"] < lower_limit) |
        (clean["amount"] > upper_limit)
    )

    log.append({
        "issue": "Unusual transaction amounts flagged",
        "dimension": "Accuracy",
        "column": "amount",
        "rows_affected": int(clean["is_outlier"].sum())
    })

    # 5. Standardise transaction dates
    clean["txn_date"] = pd.to_datetime(
        clean["txn_date"],
        format="mixed",
        errors="coerce"
    )

    log.append({
        "issue": "Transaction dates standardised",
        "dimension": "Validity",
        "column": "txn_date",
        "rows_affected": int(clean["txn_date"].isna().sum())
    })

    # 6. Merge county information from the agents dataset
    clean = clean.merge(
        agents[["agent_id", "county"]],
        on="agent_id",
        how="left",
        validate="many_to_one"
    )

    unknown_agents = clean["county"].isna().sum()
    clean["county"] = clean["county"].fillna("Unknown")

    log.append({
        "issue": "Unknown agent references",
        "dimension": "Referential Integrity",
        "column": "agent_id",
        "rows_affected": int(unknown_agents)
    })

    # Format dates as ISO strings
    clean["txn_date"] = clean["txn_date"].dt.strftime("%Y-%m-%d")

    log_df = pd.DataFrame(log)

    return clean, log_df