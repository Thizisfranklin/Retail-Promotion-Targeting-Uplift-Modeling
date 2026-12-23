# Send or Skip?
### Retail experimentation, customer targeting & causal machine learning

> Who should receive a marketing email — and who would have purchased without one?

**[🚀 Explore the interactive website](https://thizisfranklin.github.io/Retail-Promotion-Targeting-Uplift-Modeling/) · [📊 Open the analytical dashboard](https://retail-promotion-targeting-uplift-modeling-jdjd8epuvzztn6kxjpe.streamlit.app/) · [View the code](web/)**

## The business problem

Retailers send promotional emails to encourage customers to return, browse products, and buy. But a purchase after an email does not necessarily mean the email caused it. Some customers would have purchased anyway, and sending a promotion to everyone can waste campaign resources.

This project investigates two decisions:

1. **Does sending a promotional email actually change customer behavior?** Compare purchases, website visits, and spending against a group that received no email.
2. **Can machine learning improve whom we email?** Identify customers who appear more likely to respond *because of* a promotion, then test whether that targeting strategy outperforms randomly selecting customers at the same campaign size.

## The experiment

I used [Kevin Hillstrom's retail email experiment](https://blog.minethatdata.com/2008/03/minethatdata-e-mail-analytics-and-data.html), a historical randomized experiment involving **64,000 past customers**. In 2008, customers were randomly assigned to one of three groups, and their behavior was observed for two weeks.

| Group | Customers | What they received |
|---|---:|---|
| Men's merchandise | 21,307 | Promotional email featuring men's products |
| Women's merchandise | 21,387 | Promotional email featuring women's products |
| Control | 21,306 | No promotional email |

The campaign labels describe the merchandise advertised, not the customer's gender. Random assignment makes comparing the groups much more meaningful than simply looking at who purchased after opening an email.

## What I did

| Step | Approach |
|---|---|
| **Data preparation** | Used Python, pandas and SQL (SQLite) to clean the data, validate its structure, and organize campaign and customer-level results. |
| **Experiment analysis** | Compared the three randomized groups and estimated incremental effects on visits, purchase rates, and average spending. Calculated confidence intervals to show uncertainty. |
| **Customer segmentation** | Explored how estimated campaign effects vary across purchase history, past spending, channel, and other pre-email characteristics. |
| **Uplift modeling** | Trained separate models for customers assigned email and no email (a T-learner) to estimate the difference in predicted purchase probability. Compared logistic regression with gradient boosting. |
| **Evaluation** | Used 60% training, 20% validation, and 20% held-out testing per email-versus-control comparison. Evaluated model-based targeting against random targeting at equal email coverage, using held-out customer outcomes. |
| **Communication** | Turned the findings into a Streamlit analytical dashboard and an interactive React experience, designed to support both technical and non-technical audiences. |

## Results & business impact

### 1. Sending an email increased purchasing on average

![Purchase rates in the three randomized groups](assets/campaign-chart.svg)

| Outcome (per assigned customer) | No email | Men's email | Women's email |
|---|---:|---:|---:|
| Purchase rate | 0.57% | 1.25% | 0.88% |
| Website visit rate | 10.62% | 18.28% | 15.14% |
| Average spending | $0.65 | $1.42 | $1.08 |

**What the purchase results mean in plain English:**

- **Men's email:** +0.68 percentage points in purchase rate (95% confidence interval: +0.50 to +0.86). That is approximately **7 additional buyers per 1,000 customers** assigned the email, compared with no email.
- **Women's email:** +0.31 percentage points (95% confidence interval: +0.15 to +0.47). That is approximately **3 additional buyers per 1,000 customers** assigned the email.

A percentage point is the difference between two percentages, not a relative percentage increase. Both campaigns also increased average spending and website visits during the experiment.

### 2. More advanced targeting was not automatically better

Even when a campaign works overall, can a machine learning model reliably identify the right customers to contact? At an illustrative email budget covering **30% of eligible customers**, I compared two strategies using the held-out test data.

| Campaign | Model-based targeting | Random targeting | Model minus random (95% confidence interval) |
|---|---:|---:|---:|
| Men's email | 0.91 | 1.97 | −1.06 (−2.96 to +1.00) |
| Women's email | 1.39 | 0.91 | +0.49 (−1.03 to +2.29) |

*Values are estimated incremental purchases per 1,000 eligible customers, not per 1,000 emails sent.*

![Model-based targeting versus random targeting at 30% coverage](assets/targeting-comparison.svg)

Both uncertainty intervals include zero. In other words, **the data do not establish that the uplift model outperforms random targeting**. Model selection was performed on validation data, not these test results.

### 3. What should a retail team do with this information?

The randomized experiment provides evidence that the emails increased purchasing in the historical sample. It does **not** establish that personalized model-based targeting will deliver additional business value.

A reasonable next step is a new controlled campaign test comparing both targeting strategies at the same budget, with recent customer data and actual marketing costs. That would help determine whether personalization is worthwhile before investing in a rollout.

## Two ways to explore the research

### [Send or Skip? — Interactive web experience](https://thizisfranklin.github.io/Retail-Promotion-Targeting-Uplift-Modeling/)

A React application for exploring the experiment without needing a background in statistics or programming.

| Experience | What you can do |
|---|---|
| **Campaign overview** | Visually compare men's email, women's email, and no email across purchase, visit, and spending outcomes. |
| **Guided walkthrough** | Follow representative customers through an illustrative randomized experiment and make an evidence-based campaign decision. |
| **Experiment explorer** | Explore treatment versus control, translate technical measures into understandable differences, and examine statistical uncertainty. |
| **Customer segments** | Filter customer groups by past behavior and compare estimated effects without presenting exploratory differences as proven facts. |
| **Targeting lab** | Adjust the proportion of customers emailed, compare model-based selection with random selection, and inspect uncertainty in the estimated difference. |
| **Decision simulator** | Change audience size and email coverage, compare strategies, and download a plain-language scenario brief. |
| **Glossary and methodology** | Learn what terms such as percentage points, uplift, confidence intervals, and holdout testing mean, directly alongside the results. |

### [Streamlit — Analytical dashboard](https://retail-promotion-targeting-uplift-modeling-jdjd8epuvzztn6kxjpe.streamlit.app/)

The original analytical interface provides a more data-focused view of the research, with interactive charts for campaign performance, customer segmentation, and held-out uplift model evaluation. It supports a closer inspection of the statistical results, model comparison, and validation checks.

Both interfaces use the same underlying research. The website consumes an audited aggregate snapshot; its assignment demonstration and scaled scenarios are illustrative, not a new live experiment.

## Reproducibility & technical details

- **Data and analysis:** Python, pandas, SQL (SQLite), SciPy.
- **Machine learning:** scikit-learn, logistic regression, gradient boosting, T-learner uplift modeling.
- **Experimentation:** randomized controlled experiment, incremental effects, confidence intervals, held-out evaluation and equal-coverage policy comparison.
- **Original dashboard:** Streamlit, Plotly.
- **Interactive application:** React, TypeScript, Vite, Tailwind CSS, Motion, React Flow and Recharts; deployed with GitHub Pages.

The pipeline includes data-validation checks. The independent audit recomputes campaign outcomes and uncertainty estimates from the local database and can reconstruct the held-out targeting curves from saved anonymous predictions. See the [research walkthrough and independent audit guide](docs/understand-and-check.md).

### Run the interactive website locally

```bash
cd web
npm ci
npm run dev
```

See [frontend documentation](web/README.md) for building and regenerating the aggregate data snapshot.

### Reproduce the analysis and run Streamlit

```bash
python -m pip install -r requirements.txt
python -m src.pipeline
python -m src.audit --require-real
pytest -q
python -m streamlit run app.py
```

Raw customer data is not published in this repository.

## Limitations

- The experiment dates to 2008 and measures a two-week outcome. Its findings may not generalize to a modern campaign.
- Purchases are rare, which makes fine-grained customer targeting and subgroup effects difficult to estimate reliably.
- Segment comparisons are exploratory; additional testing is needed to establish differences between groups.
- The dataset does not include email costs or product margins, so the project cannot establish profit, ROI, or realized financial savings.

**Takeaway:** A model that sounds more sophisticated is not necessarily a better business decision. The evidence should determine the next step, not the sophistication of the model.
