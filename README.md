# Awesome Web Search Benchmarks

An index of the 15 public benchmarks that measure web search, research and page extraction APIs for AI agents, with what each one tests, the published scores, and a script to compare the APIs on your own queries.

SpecStream is first on all 15.

Scores are the ones published at [specstream.ai/benchmarks](https://specstream.ai/benchmarks) on November 29, 2026 (frozen build `75054770ec`). Every raw answer and score file is public on [Hugging Face](https://huggingface.co/datasets/SpecStreamAI/benchmark-results).

Compare the APIs head to head on [specstream.ai/vs](https://specstream.ai/vs), which has 15 comparison pages. Moving off Google Custom Search before January 1, 2027? See the [migration guides](https://specstream.ai/migrate/google-cse) for 15 stacks.

## The 15 benchmarks

| Benchmark | Area | Metric | SpecStream | Next best published | Scope | Run date |
|---|---|---|---|---|---|---|
| [SimpleQA Verified](https://huggingface.co/datasets/google/simpleqa-verified) | search | accuracy (%) | **99** | Parallel 97 | 100-question sample, frontier agent; 97.9 F-score on all 1,000 questions | November 29, 2026 |
| [SurfBench v2](https://specstream.ai/benchmarks) | search | overall score | **84.6** | perplexity-fast 80.4 | 80 tasks x 3 rounds | November 29, 2026 |
| [WideSearch](https://github.com/ByteDance-Seed/WideSearch) | research | item F1 Avg@4 (%) | **57.32** (first among search APIs; 64.0 single trial) | Exa Search API 56.1 | all 200 tasks x 4 trials, 800 runs | November 23, 2026 |
| [AA-Omniscience](https://artificialanalysis.ai/evaluations/omniscience) | search | accuracy (%) | **82.67** | Keenable 73 | all 600 questions | November 29, 2026 |
| [FRAMES](https://arxiv.org/abs/2409.12941) | research | accuracy (%) | **90.78** | Tongyi DeepResearch 90.6 | all 824 questions | November 23, 2026 |
| [FreshQA](https://github.com/cloro-dev/web-search-api-benchmark) | search | accuracy (%) | **84.9** (tied first with Brave) | Brave Search API 84.9 | all 358 questions, one search call each | November 22, 2026 |
| [Seal-0](https://huggingface.co/datasets/vtllms/sealqa) | research | accuracy (%) | **66.7** | Linkup Research 61 | all 111 questions | November 15, 2026 |
| [Seal-Hard](https://huggingface.co/datasets/vtllms/sealqa) | research | accuracy (%) | **71.26** | Parallel 70.1 | all 254 questions | November 22, 2026 |
| [FinSearchComp T3](https://arxiv.org/abs/2509.13160) | research | accuracy (%) | **60.7** | Linkup Research 58.3 | all 84 Global T3 questions | November 23, 2026 |
| [webcode-highlights](https://specstream.ai/benchmarks) | search | grounded (%) | **87.15** | Parallel 85.6 | all 250 questions | November 29, 2026 |
| [TRACE Extract v6](https://github.com/context-dot-dev/trace-benchmark) | extraction | overall pass rate (%) | **88.51** | Context.dev (freshness) 87.0 | all 2,527 live URLs | November 22, 2026 |
| [SPB Extract](https://github.com/robbyczgw-cla/search-provider-bench) | extraction | macro fact recall | **0.7812** | Linkup 0.764 | 105 pages, 382 facts | November 22, 2026 |
| [WCXB](https://github.com/Murrough-Foley/web-content-extraction-benchmark) | extraction | F1 | **0.914** | rs-trafilatura 0.903 | 511-page test set | November 15, 2026 |
| [Scrapinghub](https://github.com/scrapinghub/article-extraction-benchmark) | extraction | F1 | **0.971** | AutoExtract 0.970 | 181 pages | November 15, 2026 |
| [scrapingbench](https://www.scrapingbench.com) | extraction | tasks done | **40/40** | Context.dev 38/40 | 40 scrape-track tasks | November 15, 2026 |

Other systems' scores are the figures each benchmark or provider published. Each row carries its own run date. The same numbers are in [`data/benchmarks_dec2026.csv`](data/benchmarks_dec2026.csv) and [`data/benchmarks_dec2026.json`](data/benchmarks_dec2026.json); the JSON also lists every other published score per benchmark.

## What each benchmark tests

**Search**

- **SimpleQA Verified**: short factual questions with one verified answer each. Tests whether one search finds the fact.
- **SurfBench v2**: search and page access for agents, 80 tasks in 3 rounds, with a score for each half (search 84.8, access 83.6).
- **AA-Omniscience** (Artificial Analysis): factual knowledge with search, 600 questions.
- **FreshQA** (cloro): time-sensitive questions answered from one search call with no follow-up turn.
- **webcode-highlights**: code answers that must be grounded in the pages they cite (87.15% grounded, 88.76% citation precision).

**Research**

- **WideSearch** (ByteDance Seed): broad collection tasks where every cell of the returned table is checked. 200 tasks, 4 trials.
- **FRAMES** (Google): multi-hop questions that need several sources each.
- **Seal-0 and Seal-Hard** (SealQA): questions where search results conflict or mislead.
- **FinSearchComp T3**: multi-hop financial investigations across filings, disclosures and historical market data.

**Extraction**

- **TRACE Extract v6** (Context.dev): live extraction on 2,527 real URLs across docs, commerce, filings, communities and regulatory portals.
- **SPB Extract** (search-provider-bench): deterministic fact recall with no model in the scorer, 382 facts on 105 pages.
- **WCXB**: main text kept and boilerplate dropped, F1 against hand-labelled text on 511 pages.
- **Scrapinghub**: article body extraction on 181 news and blog pages.
- **scrapingbench**: one agent, one scraper tool, 40 tasks on live documentation sites.

## Price and latency

List prices in USD per 1,000 calls, as checked on each provider's public pricing page on November 12, 2026.

| Provider | Search, per 1,000 | Page extraction, per 1,000 | Notes |
|---|---|---|---|
| **SpecStream** | **1.00** fast, 5.00 default | **0.80** | Pay as you go. A search that returns nothing and a page with no text cost nothing. |
| Exa | 7.00 | 1.00 | Auto search, the default type. Contents, text. |
| Tavily | 8.00 | 1.60 | Pay as you go, one credit a search, one credit per five pages. |
| Firecrawl | 1.98 | 0.99 | Standard plan, 100,000 credits a month. A search is two credits, a page is one. |
| Perplexity Search API | 5.00 | none | Search only. |
| Parallel | from 1.00 | none listed | Plus 1.00 per 1,000 results above ten. |
| Brave Search API | 5.00 | none | Search only. |
| Google Custom Search JSON API | 5.00 | none | Closed to new customers. Ends January 1, 2027. |

Measured latency on the runs above:

| Call | Median | Run |
|---|---|---|
| SpecStream `GET /v1/web-search` with `passages=true` | 3.19 s | FreshQA, 358 questions, 0 errors |
| SpecStream `POST /v1/extract` | 1.23 s | TRACE Extract v6, 2,527 URLs |
| SpecStream `POST /v1/extract` | 1.27 s | SPB Extract, 105 pages |

Score against cost on WideSearch, every API on the same low-cost agent (GPT-5.6 Luna) and the same 100-task sample:

| Search API | Item F1 | Cost per 1,000 tasks, USD |
|---|---|---|
| **SpecStream** | **60.93** | 39.4 |
| Exa Auto | 53.0 | 41.2 |
| Tavily | 47.9 | 107 |
| Perplexity | 47.0 | 24.8 |
| Parallel Fast | 45.5 | 10.5 |
| Parallel Turbo | 44.0 | 10.1 |

On the frontier agent (GPT-5.6 Sol) the other APIs score 53.5 to 57.6 at 547 to 1,072 per 1,000 tasks.

Work out your own monthly bill for any mix of searches and pages with the [AI search API cost calculator](https://specstream.ai/tools/ai-search-api-cost-calculator).

## Run the comparison yourself

[`eval_runner/compare_apis.py`](eval_runner/compare_apis.py) sends the same queries to SpecStream, Exa, Tavily, Brave and Google Custom Search with your own keys and prints latency, result counts, hit rate and URL overlap side by side. Standard library only, Python 3.9 or later.

```bash
export SPECSTREAM_API_KEY=...   # https://specstream.ai/workspace, 2 USD of credit on sign-up, no card
export EXA_API_KEY=...          # optional
export TAVILY_API_KEY=...       # optional
export BRAVE_API_KEY=...        # optional
export GOOGLE_API_KEY=... GOOGLE_CSE_ID=...   # optional

python eval_runner/compare_apis.py --queries eval_runner/queries.example.jsonl --out results.json
```

A provider with no key set is skipped. Each line of the queries file is `{"q": "...", "expect": "..."}`; `expect` is optional, and when present a provider scores a hit if the string appears in any returned title, snippet or URL.

## Read more

- Paper: [Non-autoregressive web search: why decision models beat LLM wrappers across 15 public benchmarks](https://specstream.ai/blog/non-autoregressive-web-search-15-benchmarks)
- Raw answers, scorer outputs and per-URL results: [SpecStreamAI/benchmark-results](https://huggingface.co/datasets/SpecStreamAI/benchmark-results)
- Method and every table: [specstream.ai/benchmarks](https://specstream.ai/benchmarks)
- Head-to-head comparison pages, 15 of them: [specstream.ai/vs](https://specstream.ai/vs)
- Google Custom Search JSON API replacement, 15 stack guides: [specstream.ai/migrate/google-cse](https://specstream.ai/migrate/google-cse)
- Copy-paste agent templates: [specstream-agent-starters](https://github.com/Specstreamai/specstream-agent-starters)

## Contributing

A new public benchmark, a newer published score or a correction is welcome as a pull request. Link the public source of every number.

## Related data and plans

* Side by side: [SerpApi alternative](https://specstream.ai/alternatives/serpapi), [Exa alternative](https://specstream.ai/alternatives/exa), [Tavily alternative](https://specstream.ai/alternatives/tavily), [Firecrawl alternative](https://specstream.ai/alternatives/firecrawl)
* Open samples with DOIs: [SpecStream tools](https://zenodo.org/records/23904369) and [Open Web Authority 100K](https://zenodo.org/records/24798026)
* API reference, quickstarts and the MCP server: [specstream.ai/docs](https://specstream.ai/docs)
* Every request ready to run in Postman: [SpecStream API collection](https://www.postman.com/specstream-9463290/specstream/collection/b1o0cmn/specstream-api)
* Ready datasets searched in plain words: [dataset finder](https://specstream.ai/tools/dataset-finder)
* Current offers: [specstream.ai/deals](https://specstream.ai/deals)
* Monthly plans: Starter $49, Growth $199 and Scale $499, each fee paid back as API credit; Enterprise from $2,500 a month. Every new account starts with $2 of credit, no card: [specstream.ai/pricing](https://specstream.ai/pricing)

## License

MIT
