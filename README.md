<picture>
  <source media="(max-width: 600px)" srcset="./assets/banner-mobile.svg">
  <img src="./assets/banner.svg" alt="Michael Berardi — Building Motorcycles for the Mind" width="100%">
</picture>

I'm Michael Berardi. I run [Liberty Design Studio](https://libertydesign.studio) between New York and Buenos Aires, and I build free, open-source tools at [Pareto Cybernetics](https://paretocybernetics.com).

I run many AI agents on one Mac. They got expensive. They lost track of long jobs, filled my disk and took over my browser. Each time something got in my way, I built a fix, and I share the fixes here. They run on your own computer, let you choose the AI model, and collect no usage data.

[Website](https://paretocybernetics.com) · [Benchmarks](https://paretocybernetics.com/benchmarks/) · [Games](https://paretocybernetics.com/games/) · [Mouseia](https://mouseia.org) · [X](https://x.com/ParetoCybernet)

## Start with these

### [Gauss](https://github.com/michael-berardi/gauss)

**The same work for less than half the cost.**

Most coding agents send long instructions with every request, and you pay for them each time. Gauss is a coding agent that gives the model a short prompt and one main tool. On 20 small coding tasks with the same model, it cost about 60% less than Claude Code, and both solved every task. Use your Claude Code, ChatGPT or Google Antigravity login, an API key, or a model on your own computer. [See the test](https://github.com/michael-berardi/paretobench/blob/main/docs/RESULTS.md)

### [UltraCompress](https://github.com/michael-berardi/ultracompress)

**Make room in a long session in a tenth of a second, for free.**

When a session gets too long, most agents stop and ask the model for a summary. You wait, you pay, and details get lost. UltraCompress does the job on your computer, without a model. On one real session of 330,000 tokens it took a tenth of a second, and Claude Code's own summary took 67 seconds. Your agent can still search everything that was left out. It works with Claude Code, Pi and Hermes Agent, and is built into Gauss. [See the test](https://github.com/michael-berardi/ultracompress/blob/main/docs/BENCHMARKS-CLAUDE.md)

### [Carl](https://github.com/michael-berardi/carl)

**Leave your desk and keep your agent working.**

A coding agent usually sits in a terminal, so when you walk away, you lose touch with it. With Carl, you message it in Telegram and it does the work on your Mac. Before it deletes a folder, pushes code or deploys, it shows you the command and you tap Run once or Deny. It can also run jobs every few minutes, hours or days.

### [Clack](https://github.com/michael-berardi/clack)

**A programming language that tries to prove your code is right.**

Tests only cover the cases you thought of. In Clack, you write what a function needs and what it promises, and the compiler tries to prove it for every case. It is quick, too. One small test that uses its built-in data tools took 13 ms, against 27 ms in Rust, and the program was 103 KB instead of 352 KB. The Mac versions of Gauss, Carl, UltraCompress and Retex are written in it. [See the test](https://github.com/michael-berardi/clack/blob/main/docs/guide.md#measured)

### [Bezel](https://github.com/michael-berardi/bezel)

**Turn a web page into a desktop app in seconds.**

If you can build a web page, you can build a small app for Mac, Windows or Linux with a little Clack code, and you do not ship a whole browser inside it. On the same Mac, the first build of the starter app took 1.5 seconds, against 65 seconds for Tauri 2, and its window opened in a little more than half the time. The app is about 370 KB instead of 4 MB, and it leaves no build files behind, where Tauri left almost 1 GB. UltraVox, Good Night and Skribi, below, are made with it. [See the test](https://github.com/michael-berardi/bezel/blob/main/docs/guide.md#measured-benchmarks-bezel-vs-tauri-2-apple-silicon-arm64)

### [Clackium](https://github.com/michael-berardi/clackium)

**A small, fast web browser for you and your agents, in 2 MB.**

Agents and tests often run headless Chrome, which is heavy and does not have your logins. Clackium 0.2.0 is written in Clack and Bezel, with a minimalist Liquid Glass desktop browser for Mac and a headless version your agent can drive. It installs sites as standalone web apps in one click, with no Chromium inside, blocks ads and trackers, darkens pages automatically and can borrow your logins from Chrome. It takes 2.0 MB on disk (a 699 KB desktop app and a 1.3 MB headless engine) against 1.5 GB for Chrome. On Apple silicon, against stock headless Chrome, a cold screenshot took 288 ms and 59.3 MiB of memory, against 565 ms and 64.3 MiB. HTML with JavaScript took 559 ms and 30.6 MiB, against 962 ms and 59.4 MiB. Fast Markdown took 39 ms. [See the test](https://github.com/michael-berardi/clackium#readme)

## Get more from your coding agent

**[Steak Pi](https://github.com/michael-berardi/steak-pi) · Big coding jobs, split up, tested and finished**\
It splits a large job in the Pi coding agent between helpers, keeps the plan on your screen, and can run your tests after each change so mistakes show up at once. On the 20 tasks from the Gauss test, it cost over 30% less than Claude Code and solved every one, though it took longer.

**[Steak DSH](https://github.com/michael-berardi/steak-dsh) · DeepSeek's coding agent, for less**\
On 20 small tasks it cost about a quarter less than the original, and it solved every one. It can also run your tests after each edit and keep the agent's edits inside the folders you choose.

**[Steak Antigravity](https://github.com/michael-berardi/steak-antigravity) · Fewer mistakes with Google's Antigravity**\
Its editing tools cannot overwrite a file it has not opened, it can run your tests after each change, and it is reminded to finish when it stops halfway.

**[UltraPlan](https://github.com/michael-berardi/ultraplan) · See what your agent has really finished**\
Your agent's to-do list lives in a file you can open, so you always see what is finished, what is next, and what is stuck and why.

**[Subagent Protocol](https://github.com/michael-berardi/ultraterm-subagent-protocol) · Agents that work as a team**\
Short written rules stop agents from overwriting each other's files or reporting work they did not do. Each part goes to the cheapest model that can do it well, and the main agent checks the result itself.

**[ParetoBench](https://github.com/michael-berardi/paretobench) · Find out which agent is worth your money**\
Each agent or model gets the same tasks, hidden tests decide if the work is correct, and you see what it cost. The raw data is public, so you can check my numbers too.

## Keep your computer fast

**[Smart Build](https://github.com/michael-berardi/smart-build) · No more freezing when agents build**\
When several agents build at once, everything slows down. Smart Build makes the builds take turns, in a fair order, so you can keep working. Just put it in front of the command you already use.

**[TrimReaper](https://github.com/michael-berardi/TrimReaper) · Get your disk space back**\
It finds the copies and build files that agents leave behind on a Mac. Before it deletes a folder, it checks that the job is finished, that no work is unsaved and that no program is using it.

**[ultra-inference-optimization](https://github.com/michael-berardi/ultra-inference-optimization) · Faster AI models on your own computer**\
It tries one setting at a time in llama.cpp or splash, and keeps it only when the gain is clearly real and the answers do not get worse.

## Let agents use your computer, without giving it up

**[OverSeer Browser](https://github.com/michael-berardi/overseer-browser) · A browser window for each agent**\
Nothing jumps in front of you, and your tabs stay yours. When an agent needs a page you are signed in to, you can lend it that one tab.

**[Computer Use](https://github.com/michael-berardi/ultraterm-computer-use) · Let an agent work in your desktop apps**\
It can see a window, click, type and scroll. On a Mac, it does this in the background while you keep using your mouse and keyboard.

**[UltraTerm Protocol](https://github.com/michael-berardi/ultraterm-protocol) · Stop carrying messages between terminals**\
One agent in the UltraTerm app can see what another is doing, write to it or hand work over, and it all stays on your computer.

## Apps for every day

**[UltraVox](https://github.com/michael-berardi/ultravox) · Talk instead of typing**\
Dictate into other apps or turn a recording into text. Your voice never leaves your computer, and it works without internet once you have downloaded a speech model. For Mac, Windows and Linux.

**[Skribi](https://github.com/michael-berardi/skribi) · A quiet place to read and write on your Mac**\
Skribi opens Markdown files. A whole book is one continuous page, on warm paper or true black. There is no account, it never goes online, and the download is under 1 MB.

**[Good Night](https://github.com/michael-berardi/goodnight) · A softer screen in the evening**\
Your Mac's screen warms slowly around sunset, as far as a deep amber, and returns to normal around sunrise. You can also dim it down to 20%. It never asks where you are and never goes online.

**[UltraLink](https://github.com/michael-berardi/ultralink) · Your Starlink speed and outages at a glance**\
Is it the dish, or is it you? Your Mac's menu bar shows your speed and outages, and a map shows which part of the sky is blocked.

**[OpenMail](https://github.com/michael-berardi/openmail) · Your email, on your own computer**\
Read and search it offline. An AI agent can help, but only as far as you allow: you decide if it may read, organize or send, and it can never approve its own messages.

**[Concept](https://github.com/michael-berardi/concept) · A team workspace you can take with you**\
Pages, tables and boards, where every page and table row is an ordinary Markdown file that you own and can open in any text editor. Use it on a Mac or on your own server.

**[OmniTrade](https://github.com/michael-berardi/omnitrade) · Test a trading idea before you risk money**\
See how it would have done, how sure that result is, and how much you could put in before costs eat the gain. Your ideas stay on your computer.

## For developers, writers and translators

**[Retex](https://github.com/michael-berardi/retex) · Ask your own notes**\
Search a folder of Markdown files by type, date, tag or plain words, and see which file each answer came from. A search through 500 notes takes about a hundredth of a second. Connect it to your AI agent, and it can look things up instead of asking you again.

**[ultra-media-remote](https://github.com/michael-berardi/ultra-media-remote) · Know what is playing on your Mac**\
Your script or widget gets the title, artist and artwork from any app that shares them with macOS, and can play, pause or skip.

**[Champollion](https://github.com/michael-berardi/champollion) · Translate a whole book without losing any of it**\
It points out missing sections, changed numbers and passages that are suspiciously short. I made it for [Mouseia](https://mouseia.org), an open library of original texts beside new translations.

## Games

Both are free and run in your browser.

**[Castles of Sand](https://paretocybernetics.com/games/castles-of-sand/) · Knock down a villa with friends**\
Break it apart block by block.

**[Amoeba](https://paretocybernetics.com/games/amoeba/) · Eat your way up the food chain**\
You begin as a single cell.

---

The tests above come from December 2026. They use short tasks or a single example, so try the tools on your own work.

The code is free to use and change under the MIT or Apache 2.0 license. UltraVox also has an optional paid version, and its official app sends a random ID to check for a license.

Found a problem or have an idea? Open an issue in that project.
