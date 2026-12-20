<picture>
  <source media="(max-width: 600px)" srcset="./assets/banner-mobile.svg">
  <img src="./assets/banner.svg" alt="Michael Berardi — Building Motorcycles for the Mind" width="100%">
</picture>

<p align="center">
  <a href="https://paretocybernetics.com">Pareto Cybernetics</a> ·
  <a href="https://paretocybernetics.com/benchmarks/">Benchmarks</a> ·
  <a href="https://paretocybernetics.com/games/">Games</a> ·
  <a href="https://libertydesign.studio">Liberty Design Studio</a> ·
  <a href="https://mouseia.org">Mouseia</a> ·
  <a href="https://x.com/ParetoCybernet">X</a>
</p>

I'm Michael Berardi. I work between New York and Buenos Aires, run [Liberty Design Studio](https://libertydesign.studio), and publish the tools I build to run many AI coding agents on one machine under [Pareto Cybernetics](https://paretocybernetics.com).

Each project started as a fix for something that broke in daily work: slow session compaction, high harness token overhead, disks filling with agent leftovers, builds fighting over CPU, and agents stopping with work unfinished. Everything here runs locally, stays provider-neutral, sends no telemetry, and is benchmarked in the open.

---

## Start here

- **[Clack](https://paretocybernetics.com/projects/clack/)** `C11 / Clack · Apache-2.0` — Cross-platform (macOS, Linux, Windows), contract-verifying, zero-bloat native programming language evolved from Anthropic's Rattle. #1 on 50k JSON+SHA-256 (`16.99 ms`, 1.90× faster than Rust LTO, `1.91 MiB` peak RSS) and 50M compute (`18.34 ms`), with `95.3 ms` release edit rebuilds and `51.2 KiB` binaries.
- **[Bezel](https://paretocybernetics.com/projects/bezel/)** `Clack / AppKit · GTK · Win32 · Apache-2.0` — Native, capability-scoped desktop UI shell for Clack using OS WebViews (`bezel://app/` in-memory assets, built-in `--headless`/`--eval`/`--screenshot`). `258.4 KiB` standalone binaries and `1.00–1.41 s` builds vs Tauri 2's `30.02 s` / `6.39 MiB` / `866.8 MiB` `target/`.
- **[Gauss](https://github.com/michael-berardi/gauss)** `JavaScript · Node 22+ · 0 deps` — Minimal, provider-neutral coding-agent harness built around one shell tool, parallel execution, model-managed context, and compatibility shims for Claude Code and Antigravity. Also ships as the embeddable `gauss-harness` SDK powering Carl.
- **[Carl](https://github.com/michael-berardi/carl)** `TypeScript` — Multi-channel bot gateway connecting your AI agents to Telegram, Slack, Discord, a web UI, an OpenAI-compatible API, and schedules, with tap-to-approve guards and a macOS kernel sandbox. Runs on Gauss as its sole production dependency.
- **[UltraCompress](https://github.com/michael-berardi/ultracompress)** `Rust` — Deterministic local session compaction without a model call, lossless disk recall, and auto-compress on unrelated task shifts. Adapters for Pi, Claude Code, Carl, and Hermes Agent.
- **[Steak Pi](https://github.com/michael-berardi/steak-pi)** `TypeScript` — Adaptive-width subagents, local compaction, verify-after-edit, and a session plan for the Pi coding agent. Bring your own models and routes.
- **[Retex](https://github.com/michael-berardi/retex)** `Swift` — Local-first Markdown knowledge engine with a fast CLI, a read-only-by-default MCP server, Notion/Obsidian import, and encrypted exports. Your notes stay plain files.
- **[ParetoBench](https://github.com/michael-berardi/paretobench)** `Python` — One open benchmark with two benches (Harness and Model): hidden deterministic checkers, fresh fixtures, paired bootstrap intervals, and cost/time Pareto frontiers.

## Measured

| Project | Result | Baseline & source |
|---|---|---|
| **[Clack](https://paretocybernetics.com/projects/clack/)**&nbsp;`0.2.0` | **16.99 ms** (50k JSON+SHA-256, **1.91 MiB** RSS), **18.34 ms** (50M loop), **95.3 ms** edit rebuild, **51.2 KiB** binary | Rust 1.97 LTO `32.29 ms` / `343.9 KiB` / `36.8–81.3 MiB target/`, Go 1.27 `92.98 ms` ([Clack benchmarks](https://github.com/michael-berardi/clack/blob/main/bench/results/apple-silicon-arm64.json), Dec&nbsp;2026) |
| **[Bezel](https://paretocybernetics.com/projects/bezel/)**&nbsp;`0.1.0` | **1.00–1.41 s** release build, **258.4 KiB** standalone binary, **0 B** app `target/`, **230.0 ms** headless WKWebView+IPC | Tauri 2 `30.02 s` build / `6.39 MiB` stripped / `866.8 MiB target/` ([Bezel benchmarks](https://github.com/michael-berardi/bezel/blob/main/bench/results/apple-silicon-arm64.json), Dec&nbsp;2026) |
| **[Gauss](https://github.com/michael-berardi/gauss)**&nbsp;`0.4.2` | **0.49×** cost (`$0.0094` vs `$0.0192`), **40/40** correct, cheaper in 40/40 pairs | Claude Code `2.1.345`, Sonnet 5.5 ([ParetoBench](https://github.com/michael-berardi/paretobench/tree/main/benchmarks/2026-12-11-harness-sonnet-short), Dec&nbsp;2026) |
| **[Steak&nbsp;Pi](https://github.com/michael-berardi/steak-pi)**&nbsp;`0.50.2` | **0.52×** cost (`$0.0099` vs `$0.0192`), **40/40** correct, cheaper in 39/40 pairs | Claude Code `2.1.345`, Sonnet 5.5 ([ParetoBench](https://github.com/michael-berardi/paretobench/tree/main/benchmarks/2026-12-11-harness-sonnet-short), Dec&nbsp;2026) |
| **[Steak&nbsp;DSH](https://github.com/michael-berardi/steak-dsh)**&nbsp;`0.22.0` | **0.54×** cost (`$0.00056` vs `$0.00104`), **0.83×** time, **40/40** correct, cheaper in 32/40 pairs | Stock DSH `0.2.2-rc.1`, DeepSeek V4.1 Flash ([ParetoBench](https://github.com/michael-berardi/paretobench/tree/main/benchmarks/2026-12-11-harness-deepseek-short), Dec&nbsp;2026) |
| **[UltraCompress](https://github.com/michael-berardi/ultracompress)**&nbsp;`0.7.0` | **20 ms** (`37 MB` RSS) on a 58 MB session; **91.8%** mean context reduction; **90.3%** hit@1 / **97.9%** hit@5 recall; **$0** API cost | 24 sessions (288 samples) + 18 held-out (`100.0%` hit@5) ([BENCHMARKS.md](https://github.com/michael-berardi/ultracompress/blob/main/docs/BENCHMARKS.md)) |
| **[Carapace](https://github.com/michael-berardi/carapace)**&nbsp;`0.2.0` | **4.2–8.0 µs** core action cost (0–100 rows); **46.8 µs** at 1,000 rows over a 12-function C ABI | Release `bench` example ([architecture.md](https://github.com/michael-berardi/carapace/blob/main/docs/architecture.md)) |

<sub>Short-set harness runs test overhead and reliability on 20 small Python tasks × 2 repeats, not large-project capability; cost is list price applied to token counts. Versions listed are the exact releases measured. Full methodology, raw runs, and limits live in <a href="https://github.com/michael-berardi/paretobench/blob/main/docs/RESULTS.md">ParetoBench</a>.</sub>

If one of these tools saved you time or tokens, starring its repository is the simplest way to help other developers find it.

## How the agent stack fits together

<picture>
  <source media="(prefers-color-scheme: light) and (max-width: 600px)" srcset="./assets/stack-light-mobile.svg">
  <source media="(prefers-color-scheme: dark) and (max-width: 600px)" srcset="./assets/stack-dark-mobile.svg">
  <source media="(prefers-color-scheme: light)" srcset="./assets/stack-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="./assets/stack-dark.svg">
  <img src="./assets/stack-dark.svg" alt="Pareto Cybernetics five-layer agent infrastructure stack: 01 Reach (Carl powered by Gauss), 02 Run (Gauss, Steak Pi, Steak DSH, Steak Antigravity), 03 Remember and Plan (UltraCompress, Retex, USAP, UltraPlan), 04 Operate and Hygiene (OverSeer Browser, Computer Use, UTP, Rusty Mirror, Smart Build, TrimReaper, uio), and 05 Measure (ParetoBench benchmarking the harness and memory layers)." width="100%">
</picture>

Each tool works standalone. Together they cover reaching your agents, running them on any model, preserving context and notes across long sessions, operating real desktop apps and browsers, and keeping the host machine fast.

---

## More agent tools

### Harness plugins

| Project | Language | What it does |
|---|---|---|
| **[Steak DSH](https://github.com/michael-berardi/steak-dsh)** | JavaScript | Plugin bundle and launcher for DeepSeek Harness (`dsh`) adding verify-after-edit, owned-path boundaries, and model flags (including local models and Gemini via Antigravity CLI). |
| **[Steak Antigravity](https://github.com/michael-berardi/steak-antigravity)** | Python | Native plugin for Google Antigravity CLI (`agy`) adding USAP subagent delegation, transcript sync, edit verification, owned-path guards, and shared skills. Zero npm dependencies. |

### Coordination & planning

| Project | Language | What it does |
|---|---|---|
| **[USAP](https://github.com/michael-berardi/ultraterm-subagent-protocol)** | Python / Skill | Vendor-neutral 5-step subagent delegation skill: route, parallelize within host capacity, pick model tiers, bound file ownership, and verify every result. |
| **[UltraPlan](https://github.com/michael-berardi/ultraplan)** | TypeScript | Phased task tracker (`ut-todo`) stored in local JSON and Markdown outside the agent's context window: one active task, honest blocked states, zero runtime dependencies. |

### Browser, desktop & terminal control

| Project | Language | What it does |
|---|---|---|
| **[OverSeer Browser](https://github.com/michael-berardi/overseer-browser)** | Python | Local-first JSON CLI and Chromium extension driving isolated Chrome for Testing agent windows so your everyday tabs stay yours. |
| **[UltraTerm Computer Use](https://github.com/michael-berardi/ultraterm-computer-use)** | Swift | Local desktop automation skill, CLI, and optional MCP server on macOS, Linux, and Windows with background operation and stale-screen protection. |
| **[UTP](https://github.com/michael-berardi/ultraterm-protocol)** | Python | Pure-stdlib JSON Lines protocol over private same-user Unix sockets for inspecting and controlling persistent terminal sessions with identity-bound handoffs. |
| **[Rusty Mirror](https://github.com/michael-berardi/rusty-mirror)** | Rust | Hidden, disposable, effect-denied twin of a live Tauri app window so agents can inspect the DOM, take native screenshots, and hot-swap rebuilt frontends without touching real state. |

### Machine hygiene & local inference

| Project | Language | What it does |
|---|---|---|
| **[Smart Build](https://github.com/michael-berardi/smart-build)** | Python | Fair, per-user queue for heavy builds and tests: caps machine concurrency, serializes each Git worktree, and deduplicates identical queued commands with `--coalesce`. No daemon, zero dependencies. |
| **[TrimReaper](https://github.com/michael-berardi/TrimReaper)** | Python | Reclaims coding-agent disk leftovers on macOS through 15 ordered safety gates (job state, Git status, running processes, verified archives, and receipts). CLI and MCP server. |
| **[Ultra Inference Optimization](https://github.com/michael-berardi/ultra-inference-optimization)** | Python | Pure-stdlib CLI (`uio`) that measures, bounds, and hill-climbs local LLM server throughput one change at a time with interleaved controls and quality gates. |

---

## Apps

| App | Stack | Platform | What it does |
|---|---|---|---|
| **[Skribi](https://github.com/michael-berardi/skribi)** | Rust | macOS · Windows · Linux | Calm desktop reader and editor for long works, Markdown libraries, Retex vaults, Notion/Obsidian imports, and Mouseia editions. |
| **[Concept](https://github.com/michael-berardi/concept)** | TypeScript | macOS · Self-hosted web | Team pages, databases, and boards stored as plain Markdown with Git sync and Retex compatibility. |
| **[OpenMail](https://github.com/michael-berardi/openmail)** | Go · Swift | macOS · Linux · Windows | Single-binary local IMAP store in SQLite with a native Mac app, web UI, CLI, and scoped MCP server enforcing a send policy and human approval step. |
| **[Good Night](https://github.com/michael-berardi/goodnight)** | Rust | macOS · Windows | Warms screens down to 1,200 K after sunset and dims supported displays all the way to black. Built on Carapace. |
| **[UltraLink](https://github.com/michael-berardi/ultralink)** | Swift | macOS 13+ | Lightweight menu bar monitor reading Starlink traffic, outages, and obstructions directly from the local dish with 7-day history. |
| **[OmniTrade](https://github.com/michael-berardi/omnitrade)** | C++ | macOS · Linux · Windows | Local, private quant research platform (Apache-2.0): bring your own signals, encrypted packs and profiles, trade book with confidence and capacity, web UI, and desktop app. |

## Libraries & methods

| Project | Language | What it does |
|---|---|---|
| **[Champollion](https://github.com/michael-berardi/champollion)** | Python | Source-first translation protocol, 21 offline verification checks, and PDF/EPUB typesetting for complete works — developed from [Mouseia](https://mouseia.org). |
| **[Carapace](https://github.com/michael-berardi/carapace)** | Rust | Write an app's core once in Rust and drive generated SwiftUI, Tauri/TypeScript, and Node shells over a 12-function C ABI with schema-fingerprinted bindings. Powers Good Night. |
| **[ultra-media-remote](https://github.com/michael-berardi/ultra-media-remote)** | Rust · Swift | Read macOS Now Playing metadata, artwork, transport, and volume from safe Rust without linking Apple's private MediaRemote framework. |

## Browser games

Free WebGL 2 games playable directly in the browser at [paretocybernetics.com/games](https://paretocybernetics.com/games/):

- **[Castles of Sand](https://paretocybernetics.com/games/castles-of-sand/)** — First-person multiplayer demolition: wreck a private island villa block by block with real structural collapse.
- **[Load Bearing](https://paretocybernetics.com/games/load-bearing/)** — First-person voxel demolition: find what holds a four-story mill up, cut only that, and let the floors crush down by themselves.
- **[Rust Belt](https://paretocybernetics.com/games/rust-belt/)** — Pixel-art wrecking inside a working automated foundry: cut its power, starve its guns, spill fuel, and take the core apart.
- **[Amoeba](https://paretocybernetics.com/games/amoeba/)** — Microscope evolution game: grow from a single green cell up a seven-step pond-water food chain.

---

**Licenses & contributing:** Repositories are MIT-licensed except OmniTrade (Apache-2.0). Issues and pull requests are welcome in each project; shared community guidelines live in [`.github`](https://github.com/michael-berardi/.github).

**Privacy:** This profile makes zero third-party network requests — no analytics, telemetry, tracking pixels, external badge hosts, or remote fonts. Every graphic and subset font is embedded in `assets/`.
