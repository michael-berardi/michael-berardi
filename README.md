<picture>
  <source media="(max-width: 600px)" srcset="./assets/banner-mobile.svg">
  <img src="./assets/banner.svg" alt="Michael Berardi — Building Motorcycles for the Mind" width="100%">
</picture>

I'm Michael Berardi. I run [Liberty Design Studio](https://libertydesign.studio) between New York and Buenos Aires, and I build free, open-source tools at [Pareto Cybernetics](https://paretocybernetics.com).

I run many AI agents on one Mac. They got expensive. They lost track of long jobs, filled my disk and took over my browser. Each time something got in my way, I built a fix, and I share the fixes here. They run on your own computer, let you choose the AI model, and collect no usage data.

[Website](https://paretocybernetics.com) · [Benchmarks](https://paretocybernetics.com/benchmarks/) · [Games](https://paretocybernetics.com/games/) · [Mouseia](https://mouseia.org) · [X](https://x.com/ParetoCybernet)

## Start with these

### [Gauss](https://github.com/michael-berardi/gauss)

**A coding agent that did the same work for 59% less.**

Most coding agents send long instructions with every request, and you pay for them each time. Gauss gives the model a short prompt and one main tool. On 20 small coding tasks with the same model, both agents solved every task, at $0.0088 per task for Gauss and $0.0213 for Claude Code. Use your Claude Code, ChatGPT or Google Antigravity login, an API key, or a model on your own computer. [See the test](https://github.com/michael-berardi/paretobench/blob/main/docs/RESULTS.md)

### [UltraCompress](https://github.com/michael-berardi/ultracompress)

**Make room in a long session in a tenth of a second, for free.**

When a session gets too long, most agents stop and ask the model for a summary. You wait, you pay, and details get lost. UltraCompress does the job on your computer, without a model. On one real session of 330,000 tokens it took a tenth of a second, and Claude Code's own summary took 67 seconds. Your agent can still search everything that was left out. It works with Claude Code, Pi and Hermes Agent, and is built into Gauss. [See the test](https://github.com/michael-berardi/ultracompress/blob/main/docs/BENCHMARKS-CLAUDE.md)

### [Carl](https://github.com/michael-berardi/carl)

**Leave your desk and keep your agent working.**

A coding agent usually sits in a terminal, so when you walk away, you lose touch with it. With Carl, you message it in Telegram and it does the work on your Mac. Before it deletes a folder, pushes code or deploys, it shows you the command and you tap Run once or Deny. It can also run jobs every few minutes, hours or days.

### [Clack](https://github.com/michael-berardi/clack)

**A programming language that tries to prove your code is right.**

Tests only cover the cases you thought of. In Clack, you write what a function needs and what it promises, and the compiler tries to prove it for every case. It is quick, too. One small test that uses its built-in data tools took 15 ms, against 33 ms in Rust, and the program was 53 KB instead of 352 KB. The Mac versions of Gauss, Carl, UltraCompress and Retex are written in it. [See the test](https://github.com/michael-berardi/clack/blob/main/docs/guide.md#measured)

### [Bezel](https://github.com/michael-berardi/bezel)

**Turn a web page into a desktop app in seconds.**

If you can build a web page, you can build a small Mac app with a little Clack code, and you do not ship a whole browser inside it. The first build of the starter app took 3.4 seconds, against 109 seconds for Tauri 2 on the same Mac. The app is about 300 KB instead of 4 MB, and it leaves no build files behind, where Tauri left almost 1 GB. Good Night and Skribi, below, are made with it. [See the test](https://github.com/michael-berardi/bezel/blob/main/docs/guide.md#measured-benchmarks-bezel-vs-tauri-2-apple-silicon-arm64)

## Get more from your coding agent

- **[Steak Pi](https://github.com/michael-berardi/steak-pi)** is for big jobs in the Pi coding agent. It splits the work between helpers, keeps the plan on your screen, and can run your tests after each change so mistakes show up at once. On the 20 tasks from the Gauss test, it cost 32% less than Claude Code and solved every one, though it took longer.
- **[Steak DSH](https://github.com/michael-berardi/steak-dsh)** makes DeepSeek's coding agent even cheaper. On 20 small tasks, it cost 24% less than the original and solved every one. It can also run your tests after each edit and keep the agent's edits inside the folders you choose.
- **[Steak Antigravity](https://github.com/michael-berardi/steak-antigravity)** gives Google's Antigravity better habits. Its editing tools cannot overwrite a file it has not opened, it can run your tests after each change, and it is reminded to finish when it stops halfway.
- **[UltraPlan](https://github.com/michael-berardi/ultraplan)** is for the moment your agent says "all done" and it isn't. The to-do list lives in a file you can open, so you always see what is finished, what is next, and what is stuck and why.
- **[Subagent Protocol](https://github.com/michael-berardi/ultraterm-subagent-protocol)** is a short set of rules for agents that work as a team, so they stop overwriting each other's files or reporting work they did not do. Each part goes to the cheapest model that can do it well, and the main agent checks the result itself.
- **[ParetoBench](https://github.com/michael-berardi/paretobench)** tells you which agent or model is worth your money. Each one gets the same tasks, hidden tests decide if the work is correct, and you see what it cost. The raw data is public, so you can check my numbers too.

## Keep your computer fast

- **[Smart Build](https://github.com/michael-berardi/smart-build)** stops the slowdown when several agents build at once. The builds take turns, in a fair order, and you can keep working. Just put it in front of the command you already use.
- **[TrimReaper](https://github.com/michael-berardi/TrimReaper)** gives you back the disk space that agents eat up on a Mac. Before it deletes a folder, it checks that the job is finished, that no work is unsaved and that no program is using it.
- **[ultra-inference-optimization](https://github.com/michael-berardi/ultra-inference-optimization)** looks for a faster setup when you run AI models on your own computer. It tries one setting at a time in llama.cpp or splash, and keeps it only when the gain is clearly real and the answers do not get worse.

## Let agents use your computer, without giving it up

- **[OverSeer Browser](https://github.com/michael-berardi/overseer-browser)** gives each agent its own browser window, so nothing jumps in front of you and your tabs stay yours. When an agent needs a page you are signed in to, you can lend it that one tab.
- **[Computer Use](https://github.com/michael-berardi/ultraterm-computer-use)** is for work that only happens in desktop apps. Your agent can see a window, click, type and scroll. On a Mac it does this in the background while you keep using your mouse and keyboard.
- **[Rusty Mirror](https://github.com/michael-berardi/rusty-mirror)** is for people who build Tauri apps with an agent. The agent gets a hidden copy of your app's window, where it can look, take screenshots and try changes. The window you are using stays as it is.
- **[UltraTerm Protocol](https://github.com/michael-berardi/ultraterm-protocol)** saves you from carrying messages between terminals. One agent in the UltraTerm app can see what another is doing, write to it or hand work over.

## Apps for every day

- **[UltraVox](https://github.com/michael-berardi/ultravox)** types what you say, and your voice never leaves your computer. Dictate into other apps or turn a recording into text, even without internet once you have downloaded a speech model.
- **[Skribi](https://github.com/michael-berardi/skribi)** is a quiet Mac app for reading and writing Markdown. A whole book is one continuous page, on warm paper or true black. There is no account, it never goes online, and the download is under 1 MB.
- **[Good Night](https://github.com/michael-berardi/goodnight)** makes your Mac easier to look at late in the evening. The screen warms slowly around sunset, as far as a deep amber, and returns to normal around sunrise. You can also dim it down to 20%. It never asks where you are and never goes online.
- **[UltraLink](https://github.com/michael-berardi/ultralink)** is for Starlink owners who ask "is it the dish or is it me?" Your Mac's menu bar shows speed and outages, and a map shows which part of the sky is blocked.
- **[OpenMail](https://github.com/michael-berardi/openmail)** keeps your email on your own computer, where you can read and search it offline. An AI agent can help, but only as far as you allow: you decide if it may read, organize or send, and it can never approve its own messages.
- **[Concept](https://github.com/michael-berardi/concept)** gives a team pages, tables and boards without locking them in. Every page and table row is an ordinary Markdown file that you own and can open in any text editor. Use it on a Mac or on your own server.
- **[OmniTrade](https://github.com/michael-berardi/omnitrade)** shows how a trading idea would have done before you risk money on it. You see how sure the result is, and how much you could put in before costs eat the gain. Your ideas stay on your computer.

## For developers, writers and translators

- **[Retex](https://github.com/michael-berardi/retex)** answers questions from your own notes. Search a folder of Markdown files by type, date, tag or plain words, and see which file each answer came from. A search through 500 notes takes about a hundredth of a second. Connect it to your AI agent, and it can look things up instead of asking you again.
- **[Carapace](https://github.com/michael-berardi/carapace)** is for one app on several platforms. Write its data and rules once in Rust, and use them from a Mac app, an iPhone app, a Tauri app or Node.js. Carapace writes the code that connects them. If the parts stop matching, the app refuses to connect instead of misbehaving.
- **[ultra-media-remote](https://github.com/michael-berardi/ultra-media-remote)** lets your script or widget know what is playing on your Mac. Get the title, artist and artwork from any app that shares them with macOS, and play, pause or skip.
- **[Champollion](https://github.com/michael-berardi/champollion)** helps you translate a whole book without losing any of it. It points out missing sections, changed numbers and passages that are suspiciously short. I made it for [Mouseia](https://mouseia.org), an open library of original texts beside new translations.

## Games

[Castles of Sand](https://paretocybernetics.com/games/castles-of-sand/) lets you knock down a villa block by block with friends. In [Amoeba](https://paretocybernetics.com/games/amoeba/) you begin as a single cell and eat your way up the food chain. Both are free and run in your browser.

---

The code is free to use and change under the MIT or Apache 2.0 license. UltraVox also has an optional paid version, and its official app sends a random ID to check for a license. The tests above come from December 2026. They use short tasks or a single example, so try the tools on your own work. Found a problem or have an idea? Open an issue in that project.
