<a href="https://www.mohitluthra.com"><picture><source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/mohit-luthra/mohit-luthra/main/assets/hero-phone-dark.svg"><source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/mohit-luthra/mohit-luthra/main/assets/hero-phone-light.svg"><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/mohit-luthra/mohit-luthra/main/assets/hero-dark.svg"><img src="https://raw.githubusercontent.com/mohit-luthra/mohit-luthra/main/assets/hero-light.svg" alt="AI knows everything except your business. A stack of five layers builds itself: data, causal inference, MMM, agentic AI, and a range on every answer." width="100%"></picture></a>

I'm Mohit, a data scientist at Havas. For five years I have answered one expensive question for brands: **did the marketing work, and where should the next rupee go?** Now I build AI agents that can answer it without making up a number.

[Website](https://www.mohitluthra.com) &nbsp;·&nbsp; [Portfolio deck](https://www.mohitluthra.com/assets/mohit-luthra-portfolio.pdf) &nbsp;·&nbsp; [LinkedIn](https://www.linkedin.com/in/mohit-l-578080252/) &nbsp;·&nbsp; [Email](mailto:mohit.luthra2022@gmail.com)

<br>

## Can you spend ₹12 crore better than my model?

<a href="https://www.mohitluthra.com/play"><picture><source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/mohit-luthra/mohit-luthra/main/assets/play-phone-dark.svg"><source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/mohit-luthra/mohit-luthra/main/assets/play-phone-light.svg"><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/mohit-luthra/mohit-luthra/main/assets/play-dark.svg"><img src="https://raw.githubusercontent.com/mohit-luthra/mohit-luthra/main/assets/play-light.svg" alt="You have 12 crore rupees for ads. Where does it go? Click to play: 30 seconds, no login." width="100%"></picture></a>

Tap a channel, see what it sells, and get a score after 12 weeks. Everyone gets the same market today, so you can compare. **[Play now](https://www.mohitluthra.com/play)**

<br>

## Sales jumped 104%. How much did the campaign cause?

Take a guess before you open one.

<details>
<summary><b>All of it.</b> Sales went up, the campaign was live.</summary>
<br>

This is how many campaign reports are written. The campaign ran into the Q4 peak, so most of those sales were coming anyway. Try another.

</details>

<details>
<summary><b>About half.</b> Some of it must be seasonal.</summary>
<br>

Right instinct, still far too generous. Try another.

</details>

<details>
<summary><b>Around 14%.</b> The rest would have happened anyway.</summary>
<br>

Correct. I know, because I planted a 14% lift in real retail data and then tried to find it again.

<picture><source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/mohit-luthra/mohit-luthra/main/assets/lift-phone-dark.svg"><source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/mohit-luthra/mohit-luthra/main/assets/lift-phone-light.svg"><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/mohit-luthra/mohit-luthra/main/assets/lift-dark.svg"><img src="https://raw.githubusercontent.com/mohit-luthra/mohit-luthra/main/assets/lift-light.svg" alt="True lift 14%. Estimate with a counterfactual 10.6%. Before versus after 104.4%." width="100%"></picture>

Comparing before with after says 104%. A Bayesian model (BSTS) that asks "what would have happened with no campaign?" says 10.6%. Not perfect, but it would not have cost you the budget. The full notebook is in [nba-retail-decisioning](https://github.com/mohit-luthra/nba-retail-decisioning).

</details>

<br>

## What I've built

### [MMX Agents](https://github.com/mohit-luthra/mmx-agents) and Echo: agents that cannot bluff

<picture><source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/mohit-luthra/mohit-luthra/main/assets/loop-phone-dark.svg"><source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/mohit-luthra/mohit-luthra/main/assets/loop-phone-light.svg"><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/mohit-luthra/mohit-luthra/main/assets/loop-dark.svg"><img src="https://raw.githubusercontent.com/mohit-luthra/mohit-luthra/main/assets/loop-light.svg" alt="The agent proposes, you approve, code computes, and the answer comes with its range." width="100%"></picture>

Four agents prepare the data, run the marketing mix model, explain it and plan the budget. They never compute a number you see, and they never approve their own work. Switch the AI off and the whole thing still runs.

I tested it on a made-up company where I had hidden the truth: it caught 13 of 13 planted data problems, and 27 of 28 true values fell inside its ranges. It grew out of Echo, my first MMM studio, where a person signs off every one of the ten steps.

<br>

### [Pricing Lab](https://pricing-lab-seven.vercel.app): a tool that tells you not to do it

<a href="https://pricing-lab-seven.vercel.app"><img src="https://raw.githubusercontent.com/mohit-luthra/mohit-luthra/main/assets/pricing-lab.png" width="100%" alt="Pricing Lab advising against a 20% Pepsi promotion: net profit minus 25,531 dollars, likely minus 28,453 to minus 23,249, and a yellow warning that soft drinks failed the forecast check."></a>

Test a price change or a promotion before it reaches the shelf. Built on 19.3 million rows of supermarket sales, and every answer comes with a range. See the yellow bar? The model failed its own check on soft drinks, so it says so. [Try it live](https://pricing-lab-seven.vercel.app) or [read the code](https://github.com/mohit-luthra/pricing-lab).

<br>

### [tdw-rag](https://github.com/mohit-luthra/tdw-rag): old facts should fade, like old ads

<picture><source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/mohit-luthra/mohit-luthra/main/assets/decay-phone-dark.svg"><source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/mohit-luthra/mohit-luthra/main/assets/decay-phone-light.svg"><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/mohit-luthra/mohit-luthra/main/assets/decay-dark.svg"><img src="https://raw.githubusercontent.com/mohit-luthra/mohit-luthra/main/assets/decay-light.svg" alt="Similarity ranks the 2021 price of $12 first. After decay on document age, the current $25 price wins." width="100%"></picture>

Ask a chatbot for a price and it can quote one from five years ago, because the old page is the closest match. I borrowed adstock, the maths of how ads fade, and used it on documents. `pip install tdw-rag`, or [drag the half-life yourself](https://mohit-luthra.github.io/tdw-rag/). The [experiments are here](https://github.com/mohit-luthra/temporal-rag): on 99 test questions, the right document came first 57% of the time, up from 42%.

<br>

### More to open

- [**MixPilot**](https://github.com/mohit-luthra/mixpilot): gives any AI agent proper marketing measurement tools, and grades whether it picked the right method. `pip install mixpilot`
- [**Next best action**](https://github.com/mohit-luthra/nba-retail-decisioning): who to contact, on which channel, and when to leave them alone. In simulation, +116% expected profit over emailing everyone.
- [**BrandPulse AI**](https://huggingface.co/spaces/mohitluthra/brandpulse-ai): what people are saying about a brand, in one place. [Code](https://github.com/mohit-luthra/brandpulse-ai)
- [**Ticker.ai**](https://ticker-ai-psi.vercel.app/): stock research in plain words.
- [**Tokenizer visualizer**](https://mohit-luthra.github.io/bpe-tokenizer-visualizer): type a sentence and see how a language model chops it up.

<br>

**Works with:** Python, SQL, PyMC, Meridian, statsmodels, scikit-learn, CatBoost, PyTorch, BigQuery, FastAPI, React, and LLM agents with tools, retrieval and evals.

If you want to know what your marketing really did, [write to me](mailto:mohit.luthra2022@gmail.com).
