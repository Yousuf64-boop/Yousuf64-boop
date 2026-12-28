<a id="top"></a>
<img src="assets/banner.svg" width="100%" alt="Yousuf Middya — Machine Learning, Artificial Intelligence and Software Engineering">

<p align="center">
<a href="https://yousufmiddya.vercel.app/"><img width="18%" src="assets/portfolio.svg" alt="Portfolio"></a>
<a href="https://www.linkedin.com/in/yousufmidya/"><img width="18%" src="assets/linkedin.svg" alt="LinkedIn"></a>
<a href="https://yousufmiddya.vercel.app/Yousuf-Middya-Resume.pdf"><img width="18%" src="assets/resume.svg" alt="Resume"></a>
<a href="mailto:yousufmidya@gmail.com"><img width="18%" src="assets/email.svg" alt="Email"></a>
<a href="https://github.com/Yousuf64-boop?tab=repositories"><img width="18%" src="assets/repositories.svg" alt="Repositories"></a>
</p>

# Yousuf Middya

**Machine learning and backend engineering · Kolkata, India · Class of 2027**

I build Python APIs and test how models behave when the data changes. In [KrishiAI](https://github.com/Yousuf64-boop/Krishi-AI), I tested predictions across **651 Indian districts**. In [InkShift](https://github.com/Yousuf64-boop/AI-ML-Engineering-Portfolio), I traced a drop in measured accuracy to a scoring error.

I’m looking for graduate engineering roles, AI/ML internships and research collaborations, including international and remote opportunities.

[Projects](#selected-projects) · [Architecture](#inside-the-projects) · [Tools](#engineering-toolkit) · [Research](#research-and-learning) · [Activity](#public-activity) · [Contact](#contact)

## Selected projects

[Try four interactive demos on my portfolio ↗](https://yousufmiddya.vercel.app/#projects)

<table>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/Yousuf64-boop/Krishi-AI"><img width="100%" src="assets/projects/krishi.svg" alt="KrishiAI · open repository"></a>
<p>Which crop occupied the most land in a district and season? I combined a random forest and scaled KNN across <strong>34,344 records and 59 crops</strong>. Accuracy fell from <strong>81.07% to 70.95%</strong> when I held out whole districts.</p>
<a href="https://github.com/Yousuf64-boop/Krishi-AI"><b>Repository ↗</b></a> &nbsp; · &nbsp; <a href="https://github.com/Yousuf64-boop/Krishi-AI/blob/main/backend/krishiai_backend/predictor/regional/validation.json">Validation data</a>
</td>
<td width="50%" valign="top">
<a href="https://github.com/Yousuf64-boop/AI-ML-Engineering-Portfolio"><img width="100%" src="assets/projects/ink.svg" alt="InkShift · open repository"></a>
<p>Can a model fail silently? I replayed <strong>360 held-out digits</strong> through a logistic regression classifier. Accuracy changed from <strong>95.3% to 77.2%</strong> while mean confidence stayed at <strong>94.2%</strong>.</p>
<a href="https://github.com/Yousuf64-boop/AI-ML-Engineering-Portfolio"><b>Repository ↗</b></a> &nbsp; · &nbsp; <a href="https://github.com/Yousuf64-boop/AI-ML-Engineering-Portfolio/blob/main/InkShift/docs/results.csv">Benchmark CSV</a>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/Yousuf64-boop/text2sql-analyst"><img width="100%" src="assets/projects/sql.svg" alt="Text-to-SQL Analyst · open repository"></a>
<p>What if a question asks for a field that does not exist? I built a schema-aware Claude app with read-only SQLite access and <strong>13 evaluation cases</strong>, including two unanswerable questions.</p>
<a href="https://github.com/Yousuf64-boop/text2sql-analyst"><b>Repository ↗</b></a> &nbsp; · &nbsp; <a href="https://github.com/Yousuf64-boop/text2sql-analyst/blob/main/evaluate.py">Evaluation code</a>
</td>
<td width="50%" valign="top">
<a href="https://github.com/Yousuf64-boop/India-Transport-Assistant"><img width="100%" src="assets/projects/route.svg" alt="India Transport Assistant · open repository"></a>
<p>A commuter needs a route even if transit data is missing. I connected plain-English requests to routing tools and added a driving fallback. The app omits the total fare if any leg lacks a price.</p>
<a href="https://github.com/Yousuf64-boop/India-Transport-Assistant"><b>Repository ↗</b></a> &nbsp; · &nbsp; <a href="https://github.com/Yousuf64-boop/India-Transport-Assistant/blob/main/supabase/functions/_shared/agent.ts">Tool calls</a>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/Yousuf64-boop/DevFlow"><img width="100%" src="assets/projects/dev.svg" alt="DevFlow · open repository"></a>
<p>GitHub can deliver a webhook twice. I check the signature and store a unique delivery ID in MySQL before moving a Kanban task and notifying teammates over Socket.IO.</p>
<a href="https://github.com/Yousuf64-boop/DevFlow"><b>Repository ↗</b></a> &nbsp; · &nbsp; <a href="https://github.com/Yousuf64-boop/DevFlow/blob/main/backend/src/routes/webhooks.ts">Webhook code</a>
</td>
<td width="50%" valign="top">
<a href="https://github.com/Yousuf64-boop/distributed-email-scheduler"><img width="100%" src="assets/projects/queue.svg" alt="Email Job Scheduler · open repository"></a>
<p>What happens when a worker stops midway through a scheduled email? I used PostgreSQL claims and BullMQ retries to distinguish an active job from abandoned work.</p>
<a href="https://github.com/Yousuf64-boop/distributed-email-scheduler"><b>Repository ↗</b></a> &nbsp; · &nbsp; <a href="https://github.com/Yousuf64-boop/distributed-email-scheduler/blob/main/docs/DEMO.md">Recovery demo</a>
</td>
</tr>
</table>

## Inside the projects

**Try the InkShift puzzle.** The same model made the same predictions on the same images. How could its accuracy change?

<details>
<summary><b>InkShift · Reveal what changed</b></summary>

I swapped the reference codes for 3 and 8 in the evaluator. The images and predictions stayed identical. Of 296 accepted predictions, the number marked wrong rose from 2 to 59. Checking the label mapping would catch a problem that confidence alone missed.

**Data flow**  
Stratified split → scikit-learn classifier → frozen predictions → evaluator and FastAPI scoring service.

[Experiment](https://github.com/Yousuf64-boop/AI-ML-Engineering-Portfolio/blob/main/InkShift/inkshift/experiment.py) · [Offline demo instructions](https://github.com/Yousuf64-boop/AI-ML-Engineering-Portfolio/blob/main/InkShift/README.md) · [README](https://github.com/Yousuf64-boop/AI-ML-Engineering-Portfolio/blob/main/README.md)

</details>

<details>
<summary><b>KrishiAI · Architecture</b></summary>

I pooled predictions across five folds for each test. Random rows can put the same district on both sides. Grouping by district kept all its years out of training for that fold. The model got 24,366 of 34,344 first choices right on unseen districts. It predicts historical planting patterns, not yield.

**Data flow**  
React + TypeScript → Django REST → 2:1 probability vote → ranked crops and permutation SHAP explanations.

[Model code](https://github.com/Yousuf64-boop/Krishi-AI/blob/main/backend/krishiai_backend/predictor/regional/models.py) · [Offline reinforcement learning experiment](https://github.com/Yousuf64-boop/Krishi-AI/blob/main/REINFORCEMENT-LEARNING.md) · [README](https://github.com/Yousuf64-boop/Krishi-AI/blob/main/README.md)

</details>

<details>
<summary><b>Text-to-SQL Analyst · Architecture</b></summary>

Ask for average customer age. The sample database has no age field. Two cases check for withheld results, and eleven compare actual rows with reference SQL. These are test counts, not a pass rate.

**Data flow**  
Streamlit → schema and question → Claude → query checks → read-only SQLite → pandas.

[Query implementation](https://github.com/Yousuf64-boop/text2sql-analyst/blob/main/text2sql.py) · [README](https://github.com/Yousuf64-boop/text2sql-analyst/blob/main/README.md)

</details>

<details>
<summary><b>India Transport Assistant · Architecture</b></summary>

The agent can take up to four steps. An Edge Function writes query records to PostgreSQL. Without Google Routes, the fallback supports driving only.

**Data flow**  
React + TypeScript → Supabase Edge Function → Claude tool calls or rules → Google Routes or OpenStreetMap.

[Request handler](https://github.com/Yousuf64-boop/India-Transport-Assistant/blob/main/supabase/functions/transport-info/index.ts) · [README](https://github.com/Yousuf64-boop/India-Transport-Assistant/blob/main/README.md)

</details>

<details>
<summary><b>DevFlow · Architecture</b></summary>

A duplicate delivery returns early. The Docker Compose setup includes a simulator so reviewers can trigger a pull request locally.

**Data flow**  
Pull request → Express signature check → MySQL delivery record → task update → Socket.IO → React board.

[Simulator](https://github.com/Yousuf64-boop/DevFlow/blob/main/backend/scripts/simulate.ts) · [Mobile client](https://github.com/Yousuf64-boop/DevFlow/blob/main/mobile/README.md) · [README](https://github.com/Yousuf64-boop/DevFlow/blob/main/README.md)

</details>

<details>
<summary><b>Email Job Scheduler · Architecture</b></summary>

The worker checks the row state before sending. A fresh claim delays another attempt. The recovery logic can reclaim stale work, and per-sender limits defer overflow.

**Data flow**  
Next.js → Express → PostgreSQL → Redis and BullMQ → mail worker.

[Claim policy](https://github.com/Yousuf64-boop/distributed-email-scheduler/blob/main/backend/src/workers/claimPolicy.ts) · [Worker](https://github.com/Yousuf64-boop/distributed-email-scheduler/blob/main/backend/src/workers/emailWorker.ts) · [README](https://github.com/Yousuf64-boop/distributed-email-scheduler/blob/main/README.md)

</details>

## Engineering toolkit

Each icon opens a project where I used the tool.

<a href="https://github.com/Yousuf64-boop/Krishi-AI"><img src="assets/icons/python.svg" width="29" alt="Python" title="python · Krishi-AI"></a> &nbsp; <a href="https://github.com/Yousuf64-boop/AI-ML-Engineering-Portfolio"><img src="assets/icons/scikitlearn.svg" width="29" alt="scikit-learn" title="scikitlearn · AI-ML-Engineering-Portfolio"></a> &nbsp; <a href="https://github.com/Yousuf64-boop/AI-ML-Engineering-Portfolio"><img src="assets/icons/numpy.svg" width="29" alt="NumPy" title="numpy · AI-ML-Engineering-Portfolio"></a> &nbsp; <a href="https://github.com/Yousuf64-boop/text2sql-analyst"><img src="assets/icons/pandas.svg" width="29" alt="pandas" title="pandas · text2sql-analyst"></a> &nbsp; <a href="https://github.com/Yousuf64-boop/Krishi-AI"><img src="assets/icons/django.svg" width="29" alt="Django" title="django · Krishi-AI"></a> &nbsp; <a href="https://github.com/Yousuf64-boop/AI-ML-Engineering-Portfolio"><img src="assets/icons/fastapi.svg" width="29" alt="FastAPI" title="fastapi · AI-ML-Engineering-Portfolio"></a> &nbsp; <a href="https://github.com/Yousuf64-boop/text2sql-analyst"><img src="assets/icons/streamlit.svg" width="29" alt="Streamlit" title="streamlit · text2sql-analyst"></a> &nbsp; <a href="https://github.com/Yousuf64-boop/text2sql-analyst"><img src="assets/icons/sqlite.svg" width="29" alt="SQLite" title="sqlite · text2sql-analyst"></a> &nbsp; <a href="https://github.com/Yousuf64-boop/India-Transport-Assistant"><img src="assets/icons/typescript.svg" width="29" alt="TypeScript" title="typescript · India-Transport-Assistant"></a> &nbsp; <a href="https://github.com/Yousuf64-boop/DevFlow"><img src="assets/icons/react.svg" width="29" alt="React" title="react · DevFlow"></a> &nbsp; <a href="https://github.com/Yousuf64-boop/DevFlow"><img src="assets/icons/nodedotjs.svg" width="29" alt="Node.js" title="nodedotjs · DevFlow"></a> &nbsp; <a href="https://github.com/Yousuf64-boop/DevFlow"><img src="assets/icons/socketdotio.svg" width="29" alt="Socket.io" title="socketdotio · DevFlow"></a> &nbsp; <a href="https://github.com/Yousuf64-boop/India-Transport-Assistant"><img src="assets/icons/supabase.svg" width="29" alt="Supabase" title="supabase · India-Transport-Assistant"></a> &nbsp; <a href="https://github.com/Yousuf64-boop/distributed-email-scheduler"><img src="assets/icons/postgresql.svg" width="29" alt="PostgreSQL" title="postgresql · distributed-email-scheduler"></a> &nbsp; <a href="https://github.com/Yousuf64-boop/DevFlow"><img src="assets/icons/mysql.svg" width="29" alt="MySQL" title="mysql · DevFlow"></a> &nbsp; <a href="https://github.com/Yousuf64-boop/distributed-email-scheduler"><img src="assets/icons/redis.svg" width="29" alt="Redis" title="redis · distributed-email-scheduler"></a> &nbsp; <a href="https://github.com/Yousuf64-boop/DevFlow"><img src="assets/icons/docker.svg" width="29" alt="Docker" title="docker · DevFlow"></a> &nbsp; <a href="https://github.com/Yousuf64-boop/AI-ML-Engineering-Portfolio"><img src="assets/icons/githubactions.svg" width="29" alt="GitHub Actions" title="githubactions · AI-ML-Engineering-Portfolio"></a>

| Area | Tools in my public work |
| --- | --- |
| ML and analysis | Python, scikit-learn, NumPy, pandas, Matplotlib, Seaborn, [Jupyter](https://github.com/Yousuf64-boop/netflix-data-analysis), [NLTK](https://github.com/Yousuf64-boop/IMDb-Movie-Sentiment-Analysis) |
| Applied AI | Claude tool use, Gemini API, ONNX Runtime, vision transformers, permutation SHAP |
| APIs and applications | Django REST Framework, FastAPI, Node.js, Express, JavaScript, TypeScript, React, React Native, Vite, Tailwind CSS |
| Data and infrastructure | SQL, PostgreSQL, MySQL, SQLite, Redis, Supabase, Git, Docker, GitHub Actions, [Java and JDBC](https://github.com/Yousuf64-boop/Student-Management-System) |

<details>
<summary><b>About me · Python introduction</b></summary>

```python
class YousufMiddya:
    location = "Kolkata, India"
    degree = "B.Tech CSE (AI & ML)"
    graduation = 2027
    languages = ["Python", "Java", "JavaScript", "TypeScript", "SQL"]
    interests = ["Machine learning", "Generative AI", "Backend systems"]
    open_to_work = True

    def mission(self):
        return "Build models people can test and APIs they can use."
```

</details>

## Research and learning

**Narula Institute of Technology** · B.Tech in Computer Science and Engineering, Artificial Intelligence and Machine Learning · 2027 · **8.475/10**  
**Certification** · SAP Certified Back-End Developer – ABAP Cloud

My agricultural research asks how well a model transfers to districts it has never seen. I also explored [a contextual bandit](https://github.com/Yousuf64-boop/Krishi-AI/blob/main/REINFORCEMENT-LEARNING.md) for re-ranking crops. KrishiAI keeps [satellite vegetation analysis](https://github.com/Yousuf64-boop/Krishi-AI/blob/main/backend/krishiai_backend/predictor/services/satellite_service.py), weather, soil readings and [leaf image screening](https://github.com/Yousuf64-boop/Krishi-AI/blob/main/backend/krishiai_backend/predictor/services/disease_service.py) separate from the historical benchmark. Its Gemini assistant supports English, Bengali and Hindi.

| Focus | Topics |
| --- | --- |
| Currently exploring | Model evaluation, advanced ML, deep learning, transformer architectures, generative AI and LLM tool use |
| Next experiments | Retrieval-augmented generation, agent evaluation, deployment, monitoring and MLOps |
| Longer term | Distributed systems, cloud computing, data structures and algorithms, system design |

<details>
<summary><b>Open the ML lab · animated diagrams</b></summary>

These are illustrations. The curves and points do not represent measured results.

<img width="38%" src="assets/neural-network.svg" alt="Forward propagation through four layers"> <img width="60%" src="assets/training-animation.svg" alt="Gradient descent, loss curve and decision boundary">

<img width="100%" src="assets/ml-pipeline.svg" alt="Collection, preprocessing, exploratory analysis, feature engineering, training, evaluation, API development, deployment and monitoring">

</details>

## Public activity

[![Public repositories, stars, followers and weekly commits](assets/github-stats.svg)](ACTIVITY.md)
[![Primary languages by repository count](assets/languages.svg)](ACTIVITY.md)
[![Recent public commits, pushes and most starred projects](assets/recent.svg)](ACTIVITY.md)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/snake-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/snake-light.svg">
  <img width="100%" alt="Daily public commits, with a snake following the calendar" src="assets/snake-fallback.svg">
</picture>

[Explore recent commits and all public repositories](ACTIVITY.md) · [GitHub profile](https://github.com/Yousuf64-boop)

<details>
<summary>How the dashboard counts activity</summary>

The daily snapshot counts public repositories. Stars, languages and commits cover my public non-fork repositories. Languages use GitHub’s primary language per repository, so notebooks appear separately. The graph counts commits attributed to my account on default branches, by UTC author date. The streak ends today or yesterday. GitHub’s own calendar also counts other contributions, including issues and reviews. [Static calendar](assets/snake-fallback.svg) · [Artwork credits](CREDITS.md)

</details>

## Contact

### Let's Build Something Intelligent Together.

I welcome open-source contributions and collaborations on applied AI, data science and software engineering.

[yousufmidya@gmail.com](mailto:yousufmidya@gmail.com) · [LinkedIn](https://www.linkedin.com/in/yousufmidya/) · [Portfolio](https://yousufmiddya.vercel.app/) · [Résumé (PDF)](https://yousufmiddya.vercel.app/Yousuf-Middya-Resume.pdf) · [GitHub](https://github.com/Yousuf64-boop) · [Back to top ↑](#top)

![Turning complex problems into intelligent solutions.](assets/footer.svg)
