<picture>
  <source media="(max-width: 600px)" srcset="./assets/banner-mobile.svg">
  <img src="./assets/banner.svg" alt="Michael Berardi — Building Motorcycles for the Mind" width="100%">
</picture>

# Michael Berardi

**I build open-source tools that compile faster, cost less to run, and keep you in control of your machine.**

I build free, local-first tools at [Pareto Cybernetics](https://paretocybernetics.com) and run [Liberty Design Studio](https://libertydesign.studio) between New York and Buenos Aires. Everything runs on your own machine, works with the models and files you already own, and ships with zero telemetry.

| Flagship | What it replaces | Measured advantage |
|---|---|---|
| **[Clack](https://github.com/michael-berardi/clack)** | Rust, Go, C, Python | **23/23 benchmark wins**, **64× faster rebuilds** than Rust LTO, **68 KiB** JSON CLI, compile-time contract proofs |
| **[Bezel](https://github.com/michael-berardi/bezel)** | Electron, Tauri 2 | **1.5 s first builds** vs. 65 s Tauri (**43× faster**), **371 KB** app, **0 MB** build debris |
| **[Click](https://github.com/michael-berardi/click)** | Astro, Next.js | **29 ms** warm rebuild vs. 473 ms for stock Astro (**16.3× faster**), **54 ms** cold vs. 489 ms (**9.1× faster**), **0 B client JS** |
| **[Clackium](https://github.com/michael-berardi/clackium)** | Chrome, Headless Chromium | **3.7 MB** total vs. 1.5 GB Chrome (**405× smaller**), **37 ms** warm / **317 ms** cold screenshots (**31% less RAM**), blocks **67.1%** of ads vs. uBlock Origin's 65.7%, WebMCP + Playwright `storageState` |
| **[ClackTerm](https://paretocybernetics.com/projects/clackterm/)** | iTerm2, xterm.js | **1.0 MB** Liquid Glass app vs. 277 MB iTerm2, **10.6× faster** than xterm.js on plain text (**1,629 MB/s**), **7.2×** on dense truecolor |
| **[Clack3D](https://paretocybernetics.com/projects/clack3d/)** | C17 Box3D, Rapier WASM | **1.68× faster** 1T 19,800-joint grid vs. Box3D, **347 KB** WASM (**10.1× smaller** than Rapier 0.21), **100% bit-exact** 1T == 6T == 12T, `#![forbid(unsafe_code)]` |
| **[Gauss](https://github.com/michael-berardi/gauss)** | Claude Code, heavy CLI agents | **53–58% lower cost** across short benchmarks (100% solved), **9.6× fewer** first-request tokens, **1.2 MB** binary | [Source & benchmarks](https://github.com/michael-berardi/clack3d)
| **[Jet](https://paretocybernetics.com/projects/jet/)** | llama.cpp, Splash on M5 Macs | **314 tok/s** Python (**4.5× llama.cpp**, **+49% over Splash**), **689 tok/s** code refactor (**9.7×**), **558 tok/s** 8 streams, beats Splash on all 11 metrics, **8.3 MB** install |
| **[UltraCompress](https://github.com/michael-berardi/ultracompress)** | Built-in LLM session compaction | **96 ms vs. 67.5 s** (**703× faster**), **98.6% context cut**, **0 model calls ($0)**, searchable transcript |
| **[Retex](https://github.com/michael-berardi/retex)** | Proprietary note databases | **413 KiB** binary, **4.17 ms** warm recall over 500 Markdown notes, **130 proved, 0 unproved** contracts |

The code is open. The benchmarks run stock against upstream defaults. Every raw result is public so you can verify it yourself.

[Pareto Cybernetics](https://paretocybernetics.com) · [Benchmarks](https://paretocybernetics.com/benchmarks/) · [Games](https://paretocybernetics.com/games/) · [Mouseia](https://mouseia.org) · [X](https://x.com/ParetoCybernet)

## Flagships

### [Clack](https://github.com/michael-berardi/clack)

**Native speed, memory safety, and compile-time contract proofs — with no garbage collector and no lifetime annotations.**

Clack won **23 of 23 benchmarks** against C, Rust, Go, Swift, and Blood on Apple silicon. On 50,000 JSON + SHA-256 iterations it runs in **10.9 ms** vs. 28.6 ms in Rust LTO (**2.6× faster**) and 132 ms in Python (**12× faster**), rebuilds in **28.4 ms** vs. 1,826 ms (**64× faster**), compiles to a **68.1 KiB** stripped binary, and installs 200 packages in **52 ms** vs. 211 ms in Bun. Gauss, Carl, UltraCompress, Retex, Bezel, Click, Clackium, ClackTerm, Jet, and Clack3D are built on it. [Read the benchmarks](https://github.com/michael-berardi/clack/blob/main/docs/guide.md#measured)

### [Gauss](https://github.com/michael-berardi/gauss)

**Same model. Half the bill. A 1.2 MB native coding agent for the AI logins you already pay for.**

Most coding agents burn thousands of hidden prompt tokens on every turn. Gauss sends **1,289 tokens** before your first word vs. 12,330 in Claude Code (**9.6× leaner**). Across paired ParetoBench runs on Sonnet, Haiku, and DeepSeek V4.1 Flash, Gauss hit **100% solved** at **53–58% lower cost** (58/60 Sonnet, 58/60 Haiku, 40/40 DeepSeek). Use your Claude Code, ChatGPT/Codex, or Antigravity subscription, API keys, or local models. [See the benchmarks](https://github.com/michael-berardi/gauss/blob/main/docs/benchmarks.md)

### [Bezel](https://github.com/michael-berardi/bezel)

**Build native cross-platform desktop apps at web speed — in kilobytes, not megabytes.**

Ship standard HTML/CSS/JS with a Clack backend on the OS webview already on your users' macOS, Windows, and Linux machines. Against Tauri 2 on the same starter app, Bezel cuts first build time from 65 s to **1.5 s** (**43× faster**), incremental rebuilds from 45.3 s to **1.6 s** (**28× faster**), window-on-screen latency from 202 ms to **113 ms**, binary size from 4.0 MB to **371 KB** (**11× smaller**), and build debris from 990 MB to **0 MB**. [See the comparison](https://github.com/michael-berardi/bezel/blob/main/docs/guide.md#measured-benchmarks-bezel-vs-tauri-2-apple-silicon-arm64)

### [Click](https://github.com/michael-berardi/click)

**The tabs, mobile menu and accessibility dialog still worked. The browser downloaded 0 B of JavaScript.**

I ported a live Astro agency site to Click. Mobile Lighthouse measured **2.3 s** for Largest Contentful Paint, down from 7.9 s. On a separate five-page test on an M5 Max, Click served **46,495 req/sec** vs. 11,797 for stock Astro preview with 16 local clients, using **5.5 MiB** of RAM vs. 239.9 MiB. The **2.06 MiB** Clack binary builds and serves static sites without Node or npm. [Try a copy of your Astro or Next.js site](https://github.com/michael-berardi/click#quick-start) · [See the benchmarks](https://github.com/michael-berardi/click/blob/v0.8.0/docs/BENCHMARKS.md)

### [Clackium](https://github.com/michael-berardi/clackium)

**Native macOS & Windows browser and headless agent engine — together in 3.7 MB.**

Built in Clack and Bezel, Clackium replaces 1.5 GB of Chromium with a **1.7 MB** macOS desktop browser (plus native Windows) and a **2.0 MB** headless engine (**405× smaller**). Install sites as standalone macOS Web Apps with zero Chromium, reuse Chrome logins via cookie bridge, load Playwright `storageState`, discover WebMCP tools, or run isolated CDP/WebDriver/MCP QA and WCAG audits. Against stock headless Chrome, cold screenshots run in **317 vs. 372 ms** (**1.2× faster**, **31% less RAM**: **44.1 vs. 64.1 MiB**), JS HTML in **301 vs. 325 ms** (**25% less RAM**: **43.4 vs. 58.2 MiB**), warm shots and Markdown in **37 ms**, and 200-page crawls in **83 ms** (~2,400 pages/sec). On 17 unseen ad-heavy sites, it blocked **67.1%** of ads vs. uBlock Origin (65.7%), Brave (65.4%), Ghostery (65.3%), and AdGuard (61.1%), clearing leftover slots on macOS. [Project page](https://paretocybernetics.com/projects/clackium/) · [See the benchmarks](https://github.com/michael-berardi/clackium/blob/main/docs/BENCHMARKS.md)

### [UltraCompress](https://github.com/michael-berardi/ultracompress)

**Compact a 330,000-token coding session in 96 milliseconds — for $0, with zero lost history.**

On a real 329,802-token Claude Code session, UltraCompress cut context by **98.6%** in **96 ms** with zero model calls — vs. **67.5 seconds** and a paid LLM call for Claude Code's built-in compaction (**703× faster**). Everything removed stays locally indexed for deterministic agent recall (**100% hit@5** on held-out sessions). Works with Claude Code, Pi, and Hermes Agent, and ships built into Gauss and Steak Pi. [See the A/B test](https://github.com/michael-berardi/ultracompress/blob/main/docs/BENCHMARKS-CLAUDE.md)

### [Carl](https://github.com/michael-berardi/carl)

**Your coding agent, in your pocket — with fail-closed command approval on every turn.**

Message Gauss on your Mac from Telegram or a local web UI while away from your desk. Carl parses every shell command across bash and zsh before execution: routine work runs immediately, risky operations (recursive deletes, pushes, deploys, credential reads, obfuscated `eval`) wait for a one-tap **Run once** or **Deny**, and catastrophic commands are hard-blocked unconditionally. Includes recurring schedules and zero subscription fees.

### [Retex](https://github.com/michael-berardi/retex)

**Query plain Markdown folders like a database — in 4 milliseconds, with zero lock-in.**

Compiled in Clack with **130 proved, 0 unproved** contract safety obligations, Retex packs structured YAML queries, token-budgeted natural-language recall with citations, wiki-link graphs, optimistic-locked edits, and read-only-by-default MCP agent memory into a **413 KiB** binary using **2.94 MiB peak RAM**. Queries across 500 notes run in **4.32 ms warm** (**3.7× faster** recall than its previous Swift engine). [See the benchmarks](https://github.com/michael-berardi/retex/blob/main/docs/guide.md#architecture--performance)

## Coding-agent harnesses and benchmarks

**[Steak Pi](https://github.com/michael-berardi/steak-pi) · Parallel subagents, visible plans, and post-edit verification for Pi**\
Splits large Pi jobs across workers, keeps live plan state on screen, and runs automated checks after every edit. Solved 100% of paired Sonnet tasks at **34% lower cost** than Claude Code.

**[Steak DSH](https://github.com/michael-berardi/steak-dsh) · Cut DeepSeek Harness costs by 31% with scoped edit guardrails**\
Solved all 40 paired coding runs at **31% lower cost** than stock DeepSeek Harness while adding post-edit verification and folder-scoped write boundaries.

**[Steak Antigravity](https://github.com/michael-berardi/steak-antigravity) · Safer edits, automatic checks, and a finish guard for Google Antigravity**\
Blocks blind overwrites of unread files, triggers tests automatically after edits, and stops the agent from quitting halfway with open tasks.

**[ParetoBench](https://github.com/michael-berardi/paretobench) · Measure what working code actually costs**\
Runs coding agents and models head-to-head on identical tasks with hidden deterministic tests, confidence intervals, and public raw transcripts so every efficiency claim is reproducible.

**[UltraPlan](https://github.com/michael-berardi/ultraplan) · Persistent, human-readable plans that survive context compaction**\
Stores your agent's live task state — done, active, next, and blocked with reasons — in a readable local file so long multi-step jobs never drift.

**[UltraTerm Subagent Protocol (USAP)](https://github.com/michael-berardi/ultraterm-subagent-protocol) · Multi-agent coordination without file collisions or fake "done" reports**\
A zero-runtime plain-text protocol enforcing single-writer file ownership, right-sized model delegation, and mandatory parent verification before work counts as finished.

## Cross-platform testing

**[Linack](https://paretocybernetics.com/projects/linack/) · Linux containers on Apple silicon**\
A warm arm64 container ran `uname -m` in **12.6 ms** versus **210 ms** on stock Colima. For a single command, the entire VM starts and exits in **473 ms** with the image cached.

**[PicoSoft](https://paretocybernetics.com/projects/picosoft/) · Test Windows builds on a Mac**\
Run small 64-bit console programs, inspect their Windows imports and capture a simple window without installing Windows. PicoSoft interprets x86-64 instructions and runs ARM64 code directly on Apple silicon.

## Speed, disk, and local inference

**[Jet](https://paretocybernetics.com/projects/jet/) · Run a 35B model on your own M5 Mac**\
Native Clack/Metal 4 engine for Qwen4-35B-A3B with DFlash2 speculative decoding, fused MoE and Q6_K LM head, dynamic KV cache, and GPU sampling. On M5 Max, Jet beats stock Splash on all 11 metrics and llama.cpp on all 10 it completes: **313.7 tok/s** Python (**4.5× llama.cpp**, **+49% over Splash**), **287.1 tok/s** Rust (**+40%**), **689.3 tok/s** Rust refactor (**9.7×**), **558.3 tok/s** across 8 streams, **5,470 tok/s** prefill, **5.4 s** startup, **8.3 MB** install. [Benchmarks](https://paretocybernetics.com/projects/jet/#comparison)

**[Smart Build](https://github.com/michael-berardi/smart-build) · Stop parallel coding agents from freezing your Mac**\
A 400 KB fair FIFO build queue with zero background daemons: wrap your existing build command so concurrent agents take turns cleanly without starving your desktop.

**[TrimReaper](https://github.com/michael-berardi/TrimReaper) · Reclaim gigabytes of agent build debris safely**\
Finds abandoned worktrees and build artifacts on macOS and cleans them only after verifying the job is finished, no uncommitted edits exist, and no process holds open handles.

**[ultra-inference-optimization](https://github.com/michael-berardi/ultra-inference-optimization) · Controlled tuning for local LLMs**\
Benchmarks one `llama.cpp` or `splash` knob at a time and keeps a change only when throughput gains reproduce and answer quality holds.

## Desktop and browser control for agents

**[OverSeer Browser](https://github.com/michael-berardi/overseer-browser) · Dedicated browser windows per agent — zero focus stealing**\
Every coding agent gets its own isolated browser window so your tabs stay untouched, with one-click single-tab session lending when an agent needs an authenticated page.

**[UltraTerm Computer Use](https://github.com/michael-berardi/ultraterm-computer-use) · Background macOS app automation while you keep using your mouse and keyboard**\
Lets agents inspect, click, type, and scroll inside native desktop apps in the background on macOS (plus Linux and Windows) via CLI, skill, or MCP.

**[UltraTerm Protocol](https://github.com/michael-berardi/ultraterm-protocol) · Direct agent-to-agent messaging across UltraTerm panes**\
Lets agents inspect sibling terminals, send durable notes, and hand work across sessions over a local-only socket.

## Native apps and local-first tools

**[ClackTerm](https://paretocybernetics.com/projects/clackterm/) · Native macOS Liquid Glass terminal in 1.0 MB**\
**10.6× faster** than xterm.js on plain text (**1,629 MB/s**), **7.2×** on dense truecolor (**1,164 MB/s**), **6.4×** on mixed logs (**814 MB/s**), and **3.0×** on wide CJK (**802 MB/s**), with frosted `hudWindow` chrome, per-theme opacity, and drag-to-Applications `.dmg` install. UltraTerm runs on the same engine.

**[Clack3D](https://paretocybernetics.com/projects/clack3d/) · Pure-Clack 3D physics engine replacing C17 Box3D and Rapier WASM**\
Enforces `#![forbid(unsafe_code)]` with **100% bit-exact** 1T == 6T == 12T determinism, runs the 19,800-joint grid **1.68× faster** 1T than stock Box3D (273.48 vs. 460.00 ms), ships a **347 KB** WASM bundle (**10.1× smaller** than Rapier 0.21), and powers [Castles of Sand](https://paretocybernetics.com/games/castles-of-sand/) on native macOS and WebAssembly.

**[Hornet](https://github.com/michael-berardi/hornet) · Native Bezel and Clack desktop client for Buzz relays in 1.61 MB**\
Ships a **1.61 MB** app bundle vs. 210.7 MB for stock Buzz (**131× smaller**), an **869 KB** native binary vs. 180.5 MB (**213× smaller**), **0 B** bundled sidecars vs. 30.1 MB, **28.0 MB** host footprint vs. 50.0 MB, and **354.8 ms** cold startup — with macOS Keychain custody and local CLI agent discovery. [Product page](https://paretocybernetics.com/projects/hornet/)

**[Skribi](https://github.com/michael-berardi/skribi) · Distraction-free native Mac Markdown reader and writer in under 400 KB**\
Opens an entire book as one fluid page in warm paper or true black, stores plain files you own, requires zero accounts, and never touches the network.

**[Good Night](https://github.com/michael-berardi/goodnight) · Sunset screen warming and deep dimming without location tracking**\
Gradually shifts your Mac display to deep amber at sunset and dims down to 20% using your time zone alone — under 2 MB, zero GPS permissions, zero network calls.

**[UltraLink](https://github.com/michael-berardi/ultralink) · Live Starlink telemetry in your Mac menu bar**\
Tracks real-time throughput, outage logs, and sky-obstruction maps locally from your dish — read-only, zero accounts, zero cloud polling.

**[UltraVox](https://github.com/michael-berardi/ultravox) · Private on-device dictation that never uploads your voice**\
Dictate into any app or transcribe recordings completely offline on macOS, Windows, and Linux once a speech model is downloaded.

**[OpenMail](https://github.com/michael-berardi/openmail) · Local-first email built for human-approved AI assistance**\
Keep and search your mail offline while letting agents read or draft via CLI or scoped MCP — outbound sends wait for your explicit approval by default.

**[Concept](https://github.com/michael-berardi/concept) · Team pages, tables, and boards backed by ordinary Markdown files**\
Every page and row lives as a portable plain-text Markdown file you can edit anywhere or sync with Git — available as a native Mac app or self-hosted web workspace.

**[OmniTrade](https://github.com/michael-berardi/omnitrade) · Private local strategy backtesting with real execution costs**\
Evaluate trading ideas with transaction costs, statistical confidence intervals, capacity limits, and encrypted local signals before risking live capital.

**[ultra-media-remote](https://github.com/michael-berardi/ultra-media-remote) · Scriptable macOS Now Playing telemetry and media control in 150 KB**\
Exposes active track metadata, artwork, and playback controls as clean JSON for scripts, status bars, and agents.

**[Champollion](https://github.com/michael-berardi/champollion) · Book-length scholarly translation with automated completeness audits**\
Translates full works from original texts while flagging dropped sections, altered reference numbers, and suspiciously short passages with auditable review records. Built for [Mouseia](https://mouseia.org).

## Browser games

Free, zero-install, instant play in your browser: **[Castles of Sand](https://paretocybernetics.com/games/castles-of-sand/)** (demolish a villa block by block with friends) · **[Amoeba](https://paretocybernetics.com/games/amoeba/)** (evolve from a single cell up the food chain).

---

All benchmarks reflect stock December 2026 measurements; exact workloads, hardware, and raw logs are linked from each repository. Code is MIT or Apache 2.0 licensed (UltraVox also offers an optional paid edition with an anonymous license check). Questions or bug reports: open an issue in the relevant repository.
