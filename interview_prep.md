# Data Analyst Interview Preparation

## Technical questions

### 1. What is the difference between an INNER JOIN and a LEFT JOIN?

An `INNER JOIN` returns only rows with matching keys in both tables. A `LEFT JOIN` returns every row from the left table and matching values from the right table; where there is no match, right-table columns are `NULL`. I choose the join based on the question. For example, to retain every customer even when they have not made a purchase, I start with the customer table and use a `LEFT JOIN` to transactions. I also check join keys and row counts because duplicate keys can multiply rows unexpectedly.

### 2. How do you handle missing data?

I first measure and inspect missingness by column and by relevant groups. I investigate whether values are missing because of data-entry problems, collection limitations, or because the value genuinely does not apply. I then choose a treatment that fits the meaning and analysis: correct from a reliable source, remove records only when justified, impute using an appropriate statistic or method, or retain missing values and flag them. I document the decision and compare results before and after treatment so that cleaning does not hide meaningful patterns.

### 3. When would you use the mean rather than the median?

The mean is useful when values are reasonably symmetric and extreme values do not distort the average. The median is more robust to skew and outliers, so it is often a better description of a typical income, transaction amount or waiting time when the distribution has a long tail. I inspect the distribution and outliers before choosing. I may report both when the difference itself helps explain the data.

### 4. What does a p-value mean?

A p-value is the probability, assuming the null hypothesis and the statistical model are true, of observing a result at least as extreme as the one obtained. It is not the probability that the null hypothesis is true, and it does not measure the size or practical importance of an effect. I interpret it alongside the study design, assumptions, effect size, confidence interval, sample size and potential sources of bias.

### 5. How would you investigate a sudden drop in sales?

I would first confirm that the drop is real by checking the reporting period, data refresh, missing records, duplicates, currency and calculation logic. I would compare sales with the previous period and the same period last year, then break the change down by product, branch, channel, customer segment and date. I would examine drivers such as order volume, average order value, price, stock availability, returns and marketing activity. I would validate the strongest explanations with operational teams and communicate the evidence, uncertainty and recommended next checks rather than assuming correlation proves a cause.

## Behavioural questions – STAR preparation

Use the following as preparation drafts. Before an interview, personalise the wording so every detail accurately reflects what you did and can be explained in follow-up questions.

### 6. Tell me about a time you solved a difficult data-quality problem.

**Situation:** In the Duka agent-transaction cleaning project, the source data contained missing transaction amounts and repeated transaction IDs.

**Task:** I needed to produce a reliable dataset for analysis while making the cleaning decisions transparent.

**Action:** I used Python and pandas to audit the data, identify missing values and duplicate IDs, apply documented cleaning rules, flag imputed amounts and potential outliers, and export the cleaned dataset.

**Result:** The cleaned transaction dataset contained 600 rows. The workflow addressed 22 missing amounts and 12 duplicate transaction IDs, and retained quality flags to support later analysis. I would explain the exact cleaning rules and their limitations if asked.

### 7. Tell me about a time you communicated analysis for a practical decision.

**Situation:** For my agricultural food-security capstone, I worked with a large crop-observation dataset covering multiple countries, locations, products and seasons.

**Task:** I wanted to turn raw agricultural records into analysis that could help identify where further investigation of production vulnerability may be useful.

**Action:** I used Python and pandas to audit and clean the data, explored production and yield patterns, and used SQL to rank screening priorities by country and other relevant dimensions. I also prepared visual reporting to communicate the findings.

**Result:** The project created a reproducible analytical workflow over 217,487 source records and produced screening outputs for further investigation. I make clear that these are agricultural-production screening signals, not direct measurements of household food insecurity.

## Before the interview

- Replace any draft wording that does not accurately describe your own contribution.
- Practise each technical answer aloud in 60–90 seconds.
- Be ready to explain one specific code, SQL query, chart and cleaning decision from your repositories.
- Add links to the exact public repositories and be prepared to open them during the interview.
