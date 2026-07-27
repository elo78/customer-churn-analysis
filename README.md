# Customer Churn Analysis

A first-principles exploratory analysis of subscription customer churn, built to answer a real business question: **why are we losing customers, and what should we do about it?**

![Churn Rate by Plan](churn_by_plan.png)

## Business Problem

A subscription-based company was seeing customers cancel and wanted to understand:
1. What does churn look like overall, and does it differ by plan or signup channel?
2. What factors seem to drive churn?
3. What concrete actions could reduce it?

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

Using Python (pandas, matplotlib), I:
- Profiled the dataset for shape, types, and missing values
- Calculated overall and segmented churn rates (by plan, by signup channel)
- Compared churned vs. retained customers across tenure, satisfaction, and support call volume
- Visualized churn rate by plan

## Key Findings

- **Overall churn rate: 12.4%**
- **By plan:** Basic churns highest (14.5%), followed by Premium (11.3%) and Standard (10.7%)
- **By signup channel:** Partner (17.3%) and Referral (15.4%) signups churn nearly 2x more than Organic (10.2%) or Ads (10.6%) signups
- **Churn drivers:** Churned customers, on average, had:
  - Shorter tenure (18.9 months vs. 31.0 months for retained customers)
  - Lower satisfaction (5.7/10 vs. 7.1/10)
  - More support calls in the last 90 days (2.0 vs. 1.4)

These patterns tell a coherent story: newer customers who run into friction (reflected in support call volume) become less satisfied and are more likely to leave before they're fully settled in.

## Recommendations

1. **Strengthen early-lifecycle onboarding.** Build proactive check-ins in customers' first 6 months, where churn risk is concentrated.
2. **Investigate the Partner and Referral channels.** Their churn rate is nearly double organic/ads signups — worth understanding whether it's a targeting mismatch, weaker onboarding, or expectation-setting issue at acquisition.
3. **Flag high-support-call accounts for retention outreach.** 2+ support calls in 90 days is a leading indicator, not just a symptom — proactive outreach here could catch at-risk customers before they cancel.

## Tools

Python, pandas, matplotlib

## Notes

This project used a synthetic dataset generated for practice purposes. The same workflow applies directly to real-world churn data (e.g. the [Telco Customer Churn dataset](https://www.kaggle.com/datasets/blastchar/telco-customer-churn) on Kaggle).
