# 📊 Superstore Executive BI Dashboard

Interactive Streamlit dashboard analyzing Superstore sales (2015–2018).

🔗 **Live App:** [https://superstore-dashboard-mayar.streamlit.app/](https://superstore-dashboard-mayar.streamlit.app/)

## Screenshots

![Dashboard overview](screenshots/dashboard1.png)
![Drilldown treemap](screenshots/dashboard2.png)
![Ship mode, top states and insight](screenshots/dashboard3.png)

## Features

- 4 sidebar filters (Year, Region, Category, Segment) with empty-state handling
- 5 KPI cards: Total Sales, Orders, Avg Order Value (with delta), Customers, Avg Ship Days
- 5 interactive Plotly charts: trend, comparison, treemap drilldown, relationship, top states
- Automated insight callout
- Filtered CSV download

## Business Recommendations

1. **Focus on top sub-categories.** Phones and Chairs lead sales by a wide margin, so prioritize their inventory and promotions. Consider reducing stock or bundling low performers (Fasteners, Labels, Envelopes).
2. **Double down on California and New York.** Together they generate more than twice the sales of any other state, so concentrate marketing and stock there, and investigate why other states lag.
3. **Prepare for the November–December peak.** Sales peak at the end of each year (highest: November 2018), so build inventory and staffing ahead of it and run promotions in weak months to balance demand.

## Run Locally

```bash
pip install -r requirements.txt
python -m streamlit run app.py
```

## Tech Stack

Python, Streamlit, Plotly, Pandas

## Dataset

Superstore Sales dataset (Kaggle), stored in `data/train.csv`.