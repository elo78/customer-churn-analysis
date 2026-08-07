# Customer Churn Analysis

A first-principles exploratory analysis and predictive model of subscription customer churn, built to answer a real business question: **why are we losing customers, what predicts it, and what should we do about it?**

![Churn Rate by Plan](churn_by_plan.png)

## Business Problem

A subscription-based company was seeing customers cancel and wanted to understand:
1. What does churn look like overall, and does it differ by plan or signup channel?
2. What factors seem to drive churn?
3. Can we predict which customers are at risk, so the retention team can act proactively?

## Dataset

500 customer records with the following fields:

| Column | Description |
|---|---|
| `customer_id` | Unique customer identifier |
| `plan` | Subscription tier: Basic, Standard, Premium |
| `tenure_months` | How long the customer has been subscribed |
| `monthly_charge` | Monthly billing amount |
| `support_calls_last_90d` | Number of support calls in the last 90 days |
| `satisfaction_score` | Self-reported satisfaction, 1–10 |
| `signup_channel` | How the customer was acquired: Ads, Organic, Referral, Partner |
| `churned` | 1 if the customer cancelled, 0 otherwise |

## Approach

**Exploratory analysis** (Python, pandas, matplotlib):
- Profiled the dataset for shape, types, and missing values
- Calculated overall and segmented churn rates (by plan, by signup channel)
- Compared churned vs. retained customers across tenure, satisfaction, and support call volume

**Predictive modeling** (scikit-learn):
- Trained a logistic regression model to predict churn risk from `tenure_months`, `monthly_charge`, `support_calls_last_90d`, and `satisfaction_score`
- Split data 80/20 into training and test sets
- Identified and corrected a class imbalance problem (see Findings below)

## Key Findings

**Descriptive:**
- **Overall churn rate: 12.4%**
- **By plan:** Basic churns highest (14.5%), followed by Premium (11.3%) and Standard (10.7%)
- **By signup channel:** Partner (17.3%) and Referral (15.4%) signups churn nearly 2x more than Organic (10.2%) or Ads (10.6%) signups
- **Churn drivers:** Churned customers, on average, had shorter tenure (18.9 vs. 31.0 months), lower satisfaction (5.7 vs. 7.1 / 10), and more support calls (2.0 vs. 1.4 in the last 90 days) than retained customers

**Predictive modeling:**
- An initial logistic regression model reached 85% accuracy but had **0% recall on churned customers** — it was simply predicting "not churned" for everyone, since only ~12% of customers churn. High accuracy alone was misleading here.
- After applying class weighting (`class_weight='balanced'`), accuracy dropped to 64%, but **recall on churned customers rose to 73%** — the model now actually identifies most at-risk customers, at the cost of some false positives. For a retention use case, this tradeoff is the right one: it's cheaper to reach out to a customer who wasn't going to churn than to miss one who was.

## Recommendations

1. **Strengthen early-lifecycle onboarding.** Build proactive check-ins in customers' first 6 months, where churn risk is concentrated.
2. **Investigate the Partner and Referral channels.** Their churn rate is nearly double organic/ads signups — worth understanding whether it's a targeting mismatch, weaker onboarding, or expectation-setting issue at acquisition.
3. **Use the churn model as a prioritization signal, not a hard cutoff.** Route customers flagged as at-risk to the retention team for outreach, alongside the support-call and satisfaction signals already identified.

## Tools

Python, pandas, matplotlib, scikit-learn

## Notes

This project used a synthetic dataset generated for practice purposes. The same workflow applies directly to real-world churn data (e.g. the [Telco Customer Churn dataset](https://www.kaggle.com/datasets/blastchar/telco-customer-churn) on Kaggle).
