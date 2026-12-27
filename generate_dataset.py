
from pathlib import Path

import numpy as np
import pandas as pd


# ============================================================
# 1. CONFIGURATION
# ============================================================

RANDOM_SEED = 42
N_RECORDS = 10_000

# Desired proportion of lower-risk records.
TARGET_GOOD_RATE = 0.7855

rng = np.random.default_rng(RANDOM_SEED)


# ============================================================
# 2. HELPER FUNCTIONS
# ============================================================

def sigmoid(x):
    """Convert numerical values into probabilities between 0 and 1."""
    return 1 / (1 + np.exp(-x))


def calibrate_intercept(risk_score, target_rate):
    """
    Find an intercept so the average simulated probability
    of a good outcome is approximately target_rate.
    """

    low = -10.0
    high = 10.0

    for _ in range(100):
        midpoint = (low + high) / 2

        probabilities = sigmoid(midpoint - risk_score)
        average_probability = probabilities.mean()

        if average_probability < target_rate:
            low = midpoint
        else:
            high = midpoint

    return (low + high) / 2


# ============================================================
# 3. GENERATE BORROWER DEMOGRAPHIC AND OCCUPATION DATA
# ============================================================

borrower_id = np.arange(100001, 100001 + N_RECORDS)

age = rng.integers(
    low=21,
    high=66,
    size=N_RECORDS
)

occupations = [
    "Delivery Partner",
    "Driver",
    "Freelancer",
    "Kirana Owner",
    "Small Business Owner"
]

occupation = rng.choice(
    occupations,
    size=N_RECORDS,
    p=[0.24, 0.20, 0.20, 0.18, 0.18]
)


# ============================================================
# 4. GENERATE MONTHLY INCOME
# ============================================================

# Approximate median monthly incomes in INR.
income_medians = {
    "Delivery Partner": 26000,
    "Driver": 30000,
    "Freelancer": 38000,
    "Kirana Owner": 42000,
    "Small Business Owner": 50000
}

median_income = np.array([
    income_medians[job] for job in occupation
])

# Lognormal distribution creates positive, right-skewed income.
monthly_income = rng.lognormal(
    mean=np.log(median_income),
    sigma=0.38,
    size=N_RECORDS
)

monthly_income = np.clip(
    monthly_income,
    8000,
    250000
)

monthly_income = np.round(monthly_income, 2)


# ============================================================
# 5. GENERATE INCOME CONSISTENCY
# ============================================================

income_consistency_score = rng.beta(
    a=7,
    b=2.5,
    size=N_RECORDS
)

income_consistency_score = np.round(
    income_consistency_score,
    3
)


# ============================================================
# 6. GENERATE ACTIVE LOANS
# ============================================================

# Lower-income borrowers have a slightly higher average
# simulated number of active loans.

income_pressure = np.clip(
    (60000 - monthly_income) / 50000,
    0,
    1
)

loan_rate = 0.9 + 0.8 * income_pressure

active_loans = rng.poisson(
    lam=loan_rate,
    size=N_RECORDS
)

active_loans = np.clip(
    active_loans,
    0,
    6
)


# ============================================================
# 7. GENERATE DEBT-TO-INCOME RATIO
# ============================================================

base_dti = rng.beta(
    a=2.2,
    b=4.2,
    size=N_RECORDS
)

# Financial pressure increases with lower income
# and a greater number of active loans.

debt_to_income_ratio = (
    base_dti
    + 0.08 * income_pressure
    + 0.025 * active_loans
)

debt_to_income_ratio = np.clip(
    debt_to_income_ratio,
    0.05,
    0.95
)

debt_to_income_ratio = np.round(
    debt_to_income_ratio,
    3
)


# ============================================================
# 8. GENERATE PREVIOUS DEFAULT HISTORY
# ============================================================

default_probability = sigmoid(
    -2.7
    + 1.8 * debt_to_income_ratio
    + 1.0 * (1 - income_consistency_score)
    + 0.45 * income_pressure
)

previous_default = rng.binomial(
    n=1,
    p=default_probability,
    size=N_RECORDS
)


# ============================================================
# 9. GENERATE UTILITY PAYMENT DELAYS
# ============================================================

delay_probability = np.where(
    previous_default == 1,
    0.55,
    0.25
)

has_delay = rng.binomial(
    n=1,
    p=delay_probability,
    size=N_RECORDS
)

delay_amount = rng.poisson(
    lam=np.where(previous_default == 1, 8, 3),
    size=N_RECORDS
)

utility_delay_days = np.where(
    has_delay == 1,
    delay_amount,
    0
)

utility_delay_days = np.clip(
    utility_delay_days,
    0,
    60
)


# ============================================================
# 10. GENERATE UPI TRANSACTIONS
# ============================================================

upi_rate = (
    45
    + 0.0004 * monthly_income
)

upi_transactions = rng.poisson(
    lam=upi_rate,
    size=N_RECORDS
)

upi_transactions = np.clip(
    upi_transactions,
    0,
    200
)


# ============================================================
# 11. SIMULATE THE TARGET VARIABLE
# ============================================================

# Construct a latent risk score from financial characteristics.
# This score is used ONLY to generate the target.
# It will NOT be included as a dataset feature.

income_pressure_score = np.clip(
    (
        np.log(60000)
        - np.log(monthly_income)
    ) / np.log(60000 / 10000),
    0,
    1
)

risk_score = (
    1.15 * previous_default
    + 1.35 * debt_to_income_ratio
    + 0.55 * (1 - income_consistency_score)
    + 0.45 * (utility_delay_days / 30)
    + 0.12 * active_loans
    + 0.18 * income_pressure_score
)

intercept = calibrate_intercept(
    risk_score,
    TARGET_GOOD_RATE
)

good_outcome_probability = sigmoid(
    intercept - risk_score
)

# 1 = simulated lower-risk / successful repayment outcome
# 0 = simulated higher-risk / adverse outcome

loan_status = rng.binomial(
    n=1,
    p=good_outcome_probability,
    size=N_RECORDS
)


# ============================================================
# 12. CREATE THE FINAL DATAFRAME
# ============================================================

df = pd.DataFrame({
    "borrower_id": borrower_id,
    "age": age,
    "occupation": occupation,
    "monthly_income": monthly_income,
    "income_consistency_score": income_consistency_score,
    "utility_delay_days": utility_delay_days,
    "debt_to_income_ratio": debt_to_income_ratio,
    "active_loans": active_loans,
    "upi_transactions": upi_transactions,
    "previous_default": previous_default,
    "loan_status": loan_status
})


# ============================================================
# 13. DATA VALIDATION
# ============================================================

assert df.shape == (N_RECORDS, 11)

assert df.isnull().sum().sum() == 0

assert df["borrower_id"].is_unique

assert df["loan_status"].isin([0, 1]).all()

assert df["previous_default"].isin([0, 1]).all()

assert df["monthly_income"].gt(0).all()

assert df["debt_to_income_ratio"].between(0.05, 0.95).all()

assert df["income_consistency_score"].between(0, 1).all()


# ============================================================
# 14. SAVE THE DATASET
# ============================================================

project_root = Path(__file__).resolve().parent

output_directory = project_root / "data" / "raw"

output_directory.mkdir(
    parents=True,
    exist_ok=True
)

output_path = output_directory / "synthetic_credit_data_v1.csv"

df.to_csv(
    output_path,
    index=False
)


# ============================================================
# 15. DISPLAY DATASET SUMMARY
# ============================================================

print("\n========== DATASET GENERATED ==========")

print(f"\nShape: {df.shape}")

print(f"\nSaved to: {output_path}")

print("\nFirst five records:")
print(df.head())

print("\nDataset information:")
print(df.info())

print("\nMissing values:")
print(df.isnull().sum())

print("\nDuplicate rows:")
print(df.duplicated().sum())

print("\nTarget distribution:")
print(df["loan_status"].value_counts())

print("\nTarget distribution percentage:")
print(
    df["loan_status"]
    .value_counts(normalize=True)
    .mul(100)
    .round(2)
)

print("\nNumerical summary:")
print(df.describe())

print("\nOccupation distribution:")
print(df["occupation"].value_counts())

print("\nPrevious default vs loan status:")
print(
    pd.crosstab(
        df["previous_default"],
        df["loan_status"],
        normalize="index"
    ).round(3)
)

print("\n=======================================")
