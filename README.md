# Yousuf Middya

**Machine learning & backend development** · Kolkata, India · B.Tech CSE (AI & ML), Class of 2027

I build Python APIs and test how models behave when the data changes. I’m interested in graduate roles in machine learning, data science and backend engineering.

[Connect on LinkedIn](https://www.linkedin.com/in/yousufmidya/) · [Explore my ML portfolio](https://github.com/Yousuf64-boop/AI-ML-Engineering-Portfolio) · [Browse repositories](https://github.com/Yousuf64-boop?tab=repositories)

## Try an experiment

A digit classifier runs twice on the same 360 images. Both runs produce identical predictions with **94.2% mean confidence**. The first run scores **95.3% accuracy**. The second scores **77.2%**. What changed?

<details>
<summary><strong>Reveal what happened in InkShift</strong></summary>

The evaluator swapped the labels for 3 and 8. The model kept reading the digits the same way. Only the scoring changed. A dashboard tracking confidence alone would miss the error.

[Inspect the benchmark](https://github.com/Yousuf64-boop/AI-ML-Engineering-Portfolio/blob/main/InkShift/docs/results.csv) or [download the offline demo](https://github.com/Yousuf64-boop/AI-ML-Engineering-Portfolio/archive/refs/heads/main.zip). Extract the ZIP and open `InkShift/docs/index.html`. Hide the labels and compare the swapped codes with a simulated scanner shift.

</details>

## Selected projects

| Project | What to explore |
| --- | --- |
| **[KrishiAI](https://github.com/Yousuf64-boop/Krishi-AI)** <br> Python · Django REST Framework · React | Predict the crop with the most planted area using 34,344 historical records from 651 Indian districts. [See why accuracy fell from 81.07% to 70.95% on unseen districts.](https://github.com/Yousuf64-boop/Krishi-AI#model-results) |
| **[InkShift](https://github.com/Yousuf64-boop/AI-ML-Engineering-Portfolio/tree/main/InkShift)** <br> scikit-learn · FastAPI | [Try a monitoring experiment](https://github.com/Yousuf64-boop/AI-ML-Engineering-Portfolio#try-the-demo-offline) and adjust the confidence threshold to see which errors reach users. |
| **[DevFlow](https://github.com/Yousuf64-boop/DevFlow)** <br> TypeScript · Node.js · MySQL · Socket.IO | [Simulate a pull request](https://github.com/Yousuf64-boop/DevFlow#try-the-webhook-demo) and watch a task move across a shared Kanban board. |
| **[Text-to-SQL Analyst](https://github.com/Yousuf64-boop/text2sql-analyst)** <br> Python · SQLite · Streamlit | Ask a question in English, inspect the generated SQL and [check the answers against reference queries](https://github.com/Yousuf64-boop/text2sql-analyst/blob/main/evaluate.py). |
| **[India Transport Assistant](https://github.com/Yousuf64-boop/India-Transport-Assistant)** <br> React · TypeScript · Supabase | Compare routes through Indian cities. [Explore how the app handles missing data and unavailable providers.](https://github.com/Yousuf64-boop/India-Transport-Assistant#architecture) |

<details>
<summary><strong>What should a data assistant do when the database cannot answer?</strong></summary>

Try asking for the average age of customers in the Text-to-SQL sample database. The schema has no age field. Two of the 13 evaluation cases check that no data comes back for unanswerable questions. The other eleven compare query results with hand-written SQL.

[Read the evaluation guide](https://github.com/Yousuf64-boop/text2sql-analyst#measure-accuracy)

</details>
