<!-- Muhammad Ahmad Zia (Ahmad Zia) · AI cost, security and energy optimization for ecommerce · ahmadzia.com -->
<a href="https://www.ahmadzia.com/?utm_source=github&utm_medium=profile"><img src="assets/header.svg" width="100%" alt="Muhammad Ahmad Zia (Ahmad Zia): AI consultant and green AI researcher. Cheaper, safer and greener AI for online stores, with 30+ open-source tools and agent skills."></a>

<p align="center">
<a href="https://www.ahmadzia.com/?utm_source=github&utm_medium=profile"><img src="https://img.shields.io/badge/website-ahmadzia.com-0d2018?style=for-the-badge" alt="Website ahmadzia.com"></a>
<a href="https://www.ahmadzia.com/contact?utm_source=github&utm_medium=profile"><img src="https://img.shields.io/badge/book_a_free_call-3a7a4e?style=for-the-badge" alt="Book a free call with Ahmad Zia"></a>
<a href="https://www.linkedin.com/in/muhammad-ahmadzia/"><img src="https://img.shields.io/badge/LinkedIn-0d2018?style=for-the-badge&logo=linkedin&logoColor=c5dfc9" alt="Ahmad Zia on LinkedIn"></a>
<a href="https://scholar.google.com/citations?user=sqjdX2EAAAAJ&hl=en"><img src="https://img.shields.io/badge/Google_Scholar-0d2018?style=for-the-badge&logo=googlescholar&logoColor=c5dfc9" alt="Google Scholar profile"></a>
<a href="https://orcid.org/0000-0002-3208-6246"><img src="https://img.shields.io/badge/ORCID-0000--0002--3208--6246-0d2018?style=for-the-badge&logo=orcid&logoColor=c5dfc9" alt="ORCID 0000-0002-3208-6246"></a>
</p>

## Hi, I'm Ahmad Zia

I help online stores and SaaS teams **spend less on AI, keep their AI safe, and get found by AI search**. I have worked on ecommerce and AI since 2020, and I am a green AI researcher at the University of Lahore, where I study how to make AI inference faster and use less energy.

I release the tools I build as free, MIT-licensed open source: **30+ npm and PyPI packages, each with an agent skill** for Claude Code, Codex, Cursor, Gemini CLI, GitHub Copilot and other agents that support the open Agent Skills standard.

- 💸 **Cost:** per-user LLM budgets, caching, cheap-model routing, batch pricing
- 🛡️ **Security:** prompt injection, poisoned RAG content, unsafe model files, payment logic
- 🔎 **AI visibility:** llms.txt, AI crawler logs, agentic commerce and WebMCP
- 🌱 **Sustainability:** digital product passports, green claims, returns, AI carbon reports

## The skyline I built this year

<img src="assets/skyline.svg" width="100%" alt="Isometric contribution skyline: each building is one day of GitHub contributions over the last year, taller means more.">

<img src="assets/stats.svg" width="100%" alt="Open-source reach: number of tools, npm and PyPI downloads in the last 30 days, and GitHub stars. Updated daily.">

## Start here

<table>
<tr>
<td width="50%" valign="top">
<h3><a href="https://github.com/MuhammadAhmadZia/shopbot-shield">shopbot-shield</a></h3>
<p>Prompt injection protection for store chatbots and AI shopping assistants. Blocks attempts to get free orders, fake discounts, other customers' data and tool abuse, in about 50 microseconds per message, with no API calls.</p>
<pre><code>npm install shopbot-shield</code></pre>
<p><a href="https://github.com/MuhammadAhmadZia/shopbot-shield">Repository</a> · <a href="https://www.ahmadzia.com/tools/shopbot-shield?utm_source=github&utm_medium=profile">Guide</a></p>
</td>
<td width="50%" valign="top">
<h3><a href="https://github.com/MuhammadAhmadZia/model-file-guard">model-file-guard</a></h3>
<p>Scans pickle, PyTorch, joblib and other model files for hidden code before you load them. Downloading a model from the internet and loading it can run someone else's code on your machine.</p>
<pre><code>pip install model-file-guard</code></pre>
<p><a href="https://github.com/MuhammadAhmadZia/model-file-guard">Repository</a> · <a href="https://www.ahmadzia.com/tools/model-file-guard?utm_source=github&utm_medium=profile">Guide</a></p>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<h3><a href="https://github.com/MuhammadAhmadZia/rag-content-guard">rag-content-guard</a></h3>
<p>Finds hidden instructions and poisoned documents before they reach your RAG index or AI agent: invisible text, look-alike characters and instructions planted in reviews, emails and web pages.</p>
<pre><code>npm install rag-content-guard</code></pre>
<p><a href="https://github.com/MuhammadAhmadZia/rag-content-guard">Repository</a> · <a href="https://www.ahmadzia.com/tools/rag-content-guard?utm_source=github&utm_medium=profile">Guide</a></p>
</td>
<td width="50%" valign="top">
<h3><a href="https://github.com/MuhammadAhmadZia/parallel-inference-tuner">parallel-inference-tuner</a></h3>
<p>Finds the fastest and most energy-efficient threads, workers and batch size for model serving on your own machine. It measures your model, then simulates your real traffic against a latency target.</p>
<pre><code>pip install parallel-inference-tuner</code></pre>
<p><a href="https://github.com/MuhammadAhmadZia/parallel-inference-tuner">Repository</a> · <a href="https://www.ahmadzia.com/tools/parallel-inference-tuner?utm_source=github&utm_medium=profile">Guide</a></p>
</td>
</tr>
</table>

Add any tool to your coding agent as a skill:

```bash
npx skills add MuhammadAhmadZia/shopbot-shield --skill shopbot-shield
```

## All open-source tools

🔬 = built on peer-reviewed research or published benchmarks.

<img src="assets/cost.svg" width="100%" alt="AI cost tools">

| Tool | What it does | Get it |
|---|---|---|
| [**llm-cost-shield**](https://github.com/MuhammadAhmadZia/llm-cost-shield) | Stop surprise LLM bills with per-user budgets, caching and cheap-model routing | [npm](https://www.npmjs.com/package/llm-cost-shield) · [PyPI](https://pypi.org/project/llm-cost-shield/) · [guide](https://www.ahmadzia.com/tools/llm-cost-shield?utm_source=github&utm_medium=profile) |
| [**right-size-model**](https://github.com/MuhammadAhmadZia/right-size-model) | Find the cheapest LLM that is good enough for each task, with a statistical test | [npm](https://www.npmjs.com/package/right-size-model) · [guide](https://www.ahmadzia.com/tools/right-size-model?utm_source=github&utm_medium=profile) |
| [**green-batch-ai**](https://github.com/MuhammadAhmadZia/green-batch-ai) | Run bulk AI jobs at half price and on cleaner power | [PyPI](https://pypi.org/project/green-batch-ai/) · [guide](https://www.ahmadzia.com/tools/green-batch-ai?utm_source=github&utm_medium=profile) |
| [**parallel-inference-tuner**](https://github.com/MuhammadAhmadZia/parallel-inference-tuner) 🔬 | Find the fastest, most energy-efficient threads, workers and batching for model serving | [PyPI](https://pypi.org/project/parallel-inference-tuner/) · [guide](https://www.ahmadzia.com/tools/parallel-inference-tuner?utm_source=github&utm_medium=profile) |

<img src="assets/security.svg" width="100%" alt="AI security tools">

| Tool | What it does | Get it |
|---|---|---|
| [**shopbot-shield**](https://github.com/MuhammadAhmadZia/shopbot-shield) 🔬 | Prompt injection protection for ecommerce chatbots and AI shopping assistants | [npm](https://www.npmjs.com/package/shopbot-shield) · [PyPI](https://pypi.org/project/shopbot-shield/) · [guide](https://www.ahmadzia.com/tools/shopbot-shield?utm_source=github&utm_medium=profile) |
| [**model-file-guard**](https://github.com/MuhammadAhmadZia/model-file-guard) 🔬 | Scan pickle, PyTorch, joblib and other ML model files for hidden code before you load them | [PyPI](https://pypi.org/project/model-file-guard/) · [guide](https://www.ahmadzia.com/tools/model-file-guard?utm_source=github&utm_medium=profile) |
| [**llm-store-review**](https://github.com/MuhammadAhmadZia/llm-store-review) | Security review of AI chatbots and agents in your code, mapped to the OWASP LLM Top 10 2026 | [npm](https://www.npmjs.com/package/llm-store-review) · [guide](https://www.ahmadzia.com/tools/llm-store-review?utm_source=github&utm_medium=profile) |
| [**rag-content-guard**](https://github.com/MuhammadAhmadZia/rag-content-guard) 🔬 | Find hidden instructions and poisoned documents before they reach your RAG index or AI agent | [npm](https://www.npmjs.com/package/rag-content-guard) · [PyPI](https://pypi.org/project/rag-content-guard/) · [guide](https://www.ahmadzia.com/tools/rag-content-guard?utm_source=github&utm_medium=profile) |
| [**storeguard**](https://github.com/MuhammadAhmadZia/storeguard) | Free security scanner for vibe-coded online stores | [npm](https://www.npmjs.com/package/vibe-storeguard) · [guide](https://www.ahmadzia.com/tools/storeguard?utm_source=github&utm_medium=profile) |
| [**payguard-check**](https://github.com/MuhammadAhmadZia/payguard-check) | Find payment security mistakes that give away free orders | [npm](https://www.npmjs.com/package/payguard-check) · [guide](https://www.ahmadzia.com/tools/payguard-check?utm_source=github&utm_medium=profile) |
| [**store-bot-accuracy-test**](https://github.com/MuhammadAhmadZia/store-bot-accuracy-test) | Test whether your store chatbot tells customers the truth | [npm](https://www.npmjs.com/package/store-bot-accuracy-test) · [guide](https://www.ahmadzia.com/tools/store-bot-accuracy-test?utm_source=github&utm_medium=profile) |
| [**ai-disclosure-check**](https://github.com/MuhammadAhmadZia/ai-disclosure-check) | Check that your chatbot and images tell people when AI is involved (EU AI Act Article 50) | [npm](https://www.npmjs.com/package/ai-disclosure-check) · [guide](https://www.ahmadzia.com/tools/ai-disclosure-check?utm_source=github&utm_medium=profile) |
| [**ai-privacy-check**](https://github.com/MuhammadAhmadZia/ai-privacy-check) | Find where customer data goes when your store uses AI | [npm](https://www.npmjs.com/package/ai-privacy-check) · [guide](https://www.ahmadzia.com/tools/ai-privacy-check?utm_source=github&utm_medium=profile) |
| [**agent-traffic-gate**](https://github.com/MuhammadAhmadZia/agent-traffic-gate) | Let real AI shopping agents in and keep fake bots out, with Web Bot Auth | [npm](https://www.npmjs.com/package/agent-traffic-gate) · [guide](https://www.ahmadzia.com/tools/agent-traffic-gate?utm_source=github&utm_medium=profile) |
| [**tabular-model-robustness**](https://github.com/MuhammadAhmadZia/tabular-model-robustness) 🔬 | How cheaply can an attacker get past your fraud or bot model? | [PyPI](https://pypi.org/project/tabular-model-robustness/) · [guide](https://www.ahmadzia.com/tools/tabular-model-robustness?utm_source=github&utm_medium=profile) |

<img src="assets/visibility.svg" width="100%" alt="AI search visibility tools">

| Tool | What it does | Get it |
|---|---|---|
| [**ai-ready-audit**](https://github.com/MuhammadAhmadZia/ai-ready-audit) | Check whether ChatGPT, Claude, Perplexity and Google AI can find and cite your site | [npm](https://www.npmjs.com/package/ai-ready-audit) · [guide](https://www.ahmadzia.com/tools/ai-ready-audit?utm_source=github&utm_medium=profile) |
| [**ai-traffic-insights**](https://github.com/MuhammadAhmadZia/ai-traffic-insights) | See what ChatGPT, Claude and Perplexity actually do on your site, from your own logs | [npm](https://www.npmjs.com/package/ai-traffic-insights) · [PyPI](https://pypi.org/project/ai-traffic-insights/) · [guide](https://www.ahmadzia.com/tools/ai-traffic-insights?utm_source=github&utm_medium=profile) |
| [**agentic-commerce-readiness**](https://github.com/MuhammadAhmadZia/agentic-commerce-readiness) | Get your store ready for ChatGPT shopping and AI shopping agents | [npm](https://www.npmjs.com/package/agentic-commerce-readiness) · [guide](https://www.ahmadzia.com/tools/agentic-commerce-readiness?utm_source=github&utm_medium=profile) |
| [**webmcp-store-tools**](https://github.com/MuhammadAhmadZia/webmcp-store-tools) | WebMCP tools for WooCommerce and headless stores, plus a checker for any WebMCP site | [npm](https://www.npmjs.com/package/webmcp-store-tools) · [guide](https://www.ahmadzia.com/tools/webmcp-store-tools?utm_source=github&utm_medium=profile) |
| [**astro-ai-ready**](https://github.com/MuhammadAhmadZia/astro-ai-ready) | Generate llms.txt and llms-full.txt for any Astro site on every build | [npm](https://www.npmjs.com/package/astro-ai-ready) · [guide](https://www.ahmadzia.com/tools/astro-ai-ready?utm_source=github&utm_medium=profile) |
| [**astro-seo-check**](https://github.com/MuhammadAhmadZia/astro-seo-check) | Catch SEO mistakes in Astro and static sites at build time | [npm](https://www.npmjs.com/package/astro-seo-check) · [guide](https://www.ahmadzia.com/tools/astro-seo-check?utm_source=github&utm_medium=profile) |
| [**storefront-vitals**](https://github.com/MuhammadAhmadZia/storefront-vitals) | Core Web Vitals for online stores, page type by page type | [npm](https://www.npmjs.com/package/storefront-vitals) · [guide](https://www.ahmadzia.com/tools/storefront-vitals?utm_source=github&utm_medium=profile) |

<img src="assets/sustainability.svg" width="100%" alt="Sustainable ecommerce tools">

| Tool | What it does | Get it |
|---|---|---|
| [**dpp-readiness**](https://github.com/MuhammadAhmadZia/dpp-readiness) | Is your store ready for EU digital product passports and GPSR? | [npm](https://www.npmjs.com/package/dpp-readiness) · [guide](https://www.ahmadzia.com/tools/dpp-readiness?utm_source=github&utm_medium=profile) |
| [**green-claims-check**](https://github.com/MuhammadAhmadZia/green-claims-check) | Find greenwashing risks in your product pages before regulators do | [npm](https://www.npmjs.com/package/green-claims-check) · [guide](https://www.ahmadzia.com/tools/green-claims-check?utm_source=github&utm_medium=profile) |
| [**returns-reducer**](https://github.com/MuhammadAhmadZia/returns-reducer) | Find out why products come back and what to fix first | [npm](https://www.npmjs.com/package/returns-reducer) · [guide](https://www.ahmadzia.com/tools/returns-reducer?utm_source=github&utm_medium=profile) |
| [**ai-carbon-report**](https://github.com/MuhammadAhmadZia/ai-carbon-report) 🔬 | Turn LLM usage logs into an energy, carbon and water report | [npm](https://www.npmjs.com/package/ai-carbon-report) · [guide](https://www.ahmadzia.com/tools/ai-carbon-report?utm_source=github&utm_medium=profile) |
| [**green-site-audit**](https://github.com/MuhammadAhmadZia/green-site-audit) | Measure the carbon footprint of a web page or online store | [npm](https://www.npmjs.com/package/green-site-audit) · [guide](https://www.ahmadzia.com/tools/green-site-audit?utm_source=github&utm_medium=profile) |
| [**sdg-alignment**](https://github.com/MuhammadAhmadZia/sdg-alignment) | Map products, papers and grants to UN SDG targets, with evidence | [PyPI](https://pypi.org/project/sdg-alignment/) · [guide](https://www.ahmadzia.com/tools/sdg-alignment?utm_source=github&utm_medium=profile) |

<img src="assets/research.svg" width="100%" alt="Green AI research tools">

| Tool | What it does | Get it |
|---|---|---|
| [**greeninfer**](https://github.com/MuhammadAhmadZia/greeninfer) 🔬 | Measure latency, energy, CO2 and cost per prediction for tree models | [PyPI](https://pypi.org/project/greeninfer/) · [guide](https://www.ahmadzia.com/tools/greeninfer?utm_source=github&utm_medium=profile) |
| [**green-ai-research-kit**](https://github.com/MuhammadAhmadZia/green-ai-research-kit) 🔬 | Design, run and report green AI experiments that survive peer review | [PyPI](https://pypi.org/project/green-ai-research-kit/) · [guide](https://www.ahmadzia.com/tools/green-ai-research-kit?utm_source=github&utm_medium=profile) |

Browse them with comparisons, examples and FAQs at [ahmadzia.com/tools](https://www.ahmadzia.com/tools?utm_source=github&utm_medium=profile) and [ahmadzia.com/skills](https://www.ahmadzia.com/skills?utm_source=github&utm_medium=profile).

## Research

My research is on the inference side of machine learning: how fast a trained model answers, how much energy each prediction uses, and what that costs, mostly for tree models (GBDTs) on ecommerce and health data.

| Paper | Venue | Links |
|---|---|---|
| Can one setting cut AI training energy in half? Feature bin reduction on 100,000 patient drug reviews | Journal of Computing & Biomedical Informatics, 11(02), 2026 | [DOI](https://doi.org/10.56979/1102/2026/1477) · [plain-language summary](https://www.ahmadzia.com/research/can-one-setting-cut-ai-training-energy-in-half?utm_source=github&utm_medium=profile) |
| Would a travel app send an asthma patient to a high-pollution city? Testing 81 destinations | Journal of Computing & Biomedical Informatics, 11(02), 2026 | [DOI](https://doi.org/10.56979/1102/2026/1478) · [plain-language summary](https://www.ahmadzia.com/research/would-a-travel-app-send-an-asthma-patient-to-a-polluted-city?utm_source=github&utm_medium=profile) |
| Does lowering precision speed up AI inference? 6,000 benchmarks | In press | [summary](https://www.ahmadzia.com/research/does-lowering-precision-speed-up-ai-inference?utm_source=github&utm_medium=profile) |
| Is "suitable for sensitive skin" actually safe? 1,263 skincare products | Future Cities Conference 2026 (FCC'26) | [summary](https://www.ahmadzia.com/research/is-suitable-for-sensitive-skin-actually-safe?utm_source=github&utm_medium=profile) |

Full list on [Google Scholar](https://scholar.google.com/citations?user=sqjdX2EAAAAJ&hl=en), [Scopus](https://www.scopus.com/authid/detail.uri?authorId=57221479281), [ORCID](https://orcid.org/0000-0002-3208-6246) and [ResearchGate](https://www.researchgate.net/profile/Muhammad-Zia-30). If you use [greeninfer](https://github.com/MuhammadAhmadZia/greeninfer) or [green-ai-research-kit](https://github.com/MuhammadAhmadZia/green-ai-research-kit) in a paper, each repository has a `CITATION.cff` file.

## Guides

- [How to reduce LLM costs: 10 methods ranked by what they actually save](https://www.ahmadzia.com/blog/how-to-reduce-llm-costs?utm_source=github&utm_medium=profile)
- [Prompt injection in ecommerce chatbots: real attacks and how to stop them](https://www.ahmadzia.com/blog/prompt-injection-ecommerce-chatbots?utm_source=github&utm_medium=profile)
- [Is pickle safe? ML model file scanners compared](https://www.ahmadzia.com/blog/is-pickle-safe-ml-model-scanners-compared?utm_source=github&utm_medium=profile)
- [Agent Skills explained: SKILL.md, Claude skills vs MCP](https://www.ahmadzia.com/blog/agent-skills-explained-ecommerce?utm_source=github&utm_medium=profile)
- [AI visibility for online stores: what gets you cited by ChatGPT, Claude and Perplexity](https://www.ahmadzia.com/blog/ai-visibility-llms-txt-ai-crawlers?utm_source=github&utm_medium=profile)
- [WebMCP vs MCP for online stores](https://www.ahmadzia.com/blog/webmcp-vs-mcp-online-stores?utm_source=github&utm_medium=profile)
- [Digital product passport timeline for online sellers](https://www.ahmadzia.com/blog/digital-product-passport-timeline-online-sellers?utm_source=github&utm_medium=profile)
- [How much energy does an AI query use?](https://www.ahmadzia.com/blog/ai-energy-consumption-per-query?utm_source=github&utm_medium=profile)

## Quick answers

**Who is Ahmad Zia?** Muhammad Ahmad Zia (Ahmad Zia) is an AI consultant and green AI researcher at the University of Lahore, Pakistan. He has worked on AI for ecommerce since 2020 and maintains 30+ open-source tools for AI cost, AI security, AI search visibility and sustainable ecommerce.

**Are these tools free?** Yes. Every tool here is MIT licensed and free to use in commercial projects. Most run locally with no API calls, so customer data stays on your server.

**What is an agent skill?** A folder with a `SKILL.md` file that teaches an AI coding agent how to do one job well. Each tool here ships one, so you can ask Claude Code, Codex or Cursor to run the check for you.

**Can I hire Ahmad?** Yes, for AI cost reduction, AI security reviews, AI visibility and custom AI agents for online stores. [Book a free call](https://www.ahmadzia.com/contact?utm_source=github&utm_medium=profile).

---

<p align="center">
<a href="https://www.ahmadzia.com/?utm_source=github&utm_medium=profile"><b>ahmadzia.com</b></a> · <a href="https://www.ahmadzia.com/tools?utm_source=github&utm_medium=profile">Tools</a> · <a href="https://www.ahmadzia.com/skills?utm_source=github&utm_medium=profile">Agent skills</a> · <a href="https://www.ahmadzia.com/research?utm_source=github&utm_medium=profile">Research</a> · <a href="https://www.ahmadzia.com/blog?utm_source=github&utm_medium=profile">Insights</a> · <a href="https://www.ahmadzia.com/contact?utm_source=github&utm_medium=profile">Contact</a>
</p>
