# Awesome Skydive [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

> A curated guide to OpenAI Skydive, voice-controlled computer agents and what people have actually tried with them.

Skydive lets you talk while an agent follows your screen, points things out and takes actions. Start with a task, watch the original demo, then look at where the user had to step in.

**[1,288 task observations](USE-CASES.md)** · **[56 project comparisons](PROJECTS.md)** · **[63 blocked cases](cases/blocked.md)** · [Suggest a project](contributing.md)

[Latest additions](UPDATES.md) · New projects, release links and public X demos from the monitored indexes. Updated hourly when there are changes.

## Contents

- [Start here](#start-here)
- [Use cases](#use-cases)
- [Where it breaks](#where-it-breaks)
- [Desktop alternatives](#desktop-alternatives)
- [Phones and remote control](#phones-and-remote-control)
- [Clients and integrations](#clients-and-integrations)
- [Developer tools](#developer-tools)
- [Research and benchmarks](#research-and-benchmarks)
- [Robotics](#robotics)
- [Related lists](#related-lists)
- [Contributing](#contributing)

## Start here

- [Meet Skydive](https://openai.com/index/meet-skydive/) - OpenAI’s introduction to voice, screen context and live computer use.
- [Windows announcement](https://x.com/OpenAIDevs/status/2134039628982423836) - Windows rollout and access details at launch.
- [Choose a project](PROJECTS.md) - Compare 45 alternatives, four specialized tools and seven clients by stack, license, strengths and limitations.
- [Browse by task](USE-CASES.md) - Explore 37 categories with original sources and reported outcomes.

## Use cases

These are good starting points for a first session. The prompts are suggested experiments. Use sample data and keep consequential actions under your control.

- [Find a setting](https://bluesnyaiper.com/chatgpt-skydive-guide/) - “Circle the dark mode switch and leave the setting as it is.” Check that it points without clicking.
- [Follow an origami lesson](https://x.com/annietma/status/2132561445179314680) - “Pause the video when I fall behind.” A useful example of timing across two views.
- [Correct an edit in progress](https://x.com/mocchalera/status/2132645852724469818) - “Enlarge the shape on the right. Wait, undo that.” Check which object changes.
- [Sketch an architecture](https://news.ycombinator.com/item?id=50900431) - Describe the services and ask for boundaries, then move one component.
- [Edit a video](https://x.com/Ishansharma7390/status/2132717848091132293) - Work on a duplicate timeline and compare the selected clips with your shot list.
- [Find a specific frame](https://www.macstories.net/stories/openais-skydive-redefines-computer-use-again/) - Describe a visual detail and ask the agent to stop on the clearest match.
- [Dictate and revise an email](https://www.macstories.net/stories/openais-skydive-redefines-computer-use-again/) - Change the wording mid-sentence and leave the message in drafts.
- [Test an interface](https://x.com/arhansinghal/status/2132736592934821994) - Give a goal without naming controls. Watch for navigation mistakes that reveal confusing labels.
- [Trace a screenshot](https://x.com/jukan05/status/2132693832068386900) - Ask for the original post and compare the actual source with the screenshot.
- [Build a shopping cart](https://www.macstories.net/stories/openais-skydive-redefines-computer-use-again/) - Check quantities and totals, then stop before checkout.
- [Use a phone as a microphone](https://x.com/rileybrown/status/2132711970751082558) - Compare what runs on the phone with what still requires the Mac.

## Where it breaks

- [An older copy opens](https://x.com/mattshumer_/status/2132554507712434652) - Ask the agent to identify the active window before switching to an existing session.
- [An ordinary tab opens](https://www.reddit.com/r/ChatGPT/comments/1yl10bz/im_pretty_blown_away_by_skydive_in_chatgpt/) - Check the private browsing indicator before entering any information.
- [Manual input interrupts work](https://github.com/openai/codex/issues/68138) - Test takeover before relying on parallel tasks.
- [Screen reader feedback is missing](https://www.reddit.com/r/ChatGPT/comments/1ykxdpf/comment/19u52xw3m21j6/) - Check the spoken feedback path with the assistive technology you use.
- [A diagram improves only partly](https://note.com/masa_wunder/n/n178768645602) - Verify each requested change separately.

See [all blocked examples](cases/blocked.md) and [the outcome counts](USE-CASES.md). Several examples may come from a single recording. These reports cannot establish a success rate.

## Desktop alternatives

- [Freefall](https://github.com/walidboulanouar/freefall) - Switch between local and hosted models. Windows and Linux are in preview.
- [OpenSky](https://github.com/saadkamal/opensky) - Uses local shortcuts for simple actions such as scrolling.
- [DeskDive](https://github.com/lymvista/DeskDive) - Rust desktop agent with manual takeover and local confirmations.
- [LocalDive](https://github.com/EschatiaLabs/localdive) - On-device speech and action models with profiles for different memory budgets.
- [Opendive](https://github.com/BOT-HARI-01/opendive) - Electron implementation tested on GNOME Wayland with Ubuntu 24.04.
- [Jiwa](https://github.com/AryaBandhu/jiwa) - Voice commands in Hindi, English and Hinglish.
- [Benson](https://github.com/kenveroworks/benson) - Mac speech recognition runs locally. Screenshots can go to your model provider.
- [Doppio](https://github.com/bigai-nlco/Doppio) - Full-duplex interaction on macOS, including interruptions during tasks.
- [iCode Dive](https://github.com/icodehq/icode-dive) - Desktop actions and coding agents with a step-by-step console.

## Phones and remote control

- [Freedive](https://github.com/LarryWg/freedive) - Runs actions on Android using Accessibility permissions.
- [MuseDive](https://github.com/notef-neighbor/musedive-iphone) - Controls an iPhone using an ESP32 board as a Bluetooth keyboard and mouse.
- [Scubadive](https://github.com/HamedMP/scubadive) - iPhone companion for a Mac agent. The Mac alpha supports microphone pairing. Full phone control needs newer builds. Maintained by this list’s author.
- [Droid](https://github.com/AlexanderDetkov/droid) - Runs Android tasks on a separate display.

## Clients and integrations

These use an existing Skydive session. Check compatibility and account requirements first.

- [Freefall by Ivan Malison](https://github.com/colonelpanic8/freefall) - Unofficial Linux, Windows and Android client. The similarly named desktop alternative is a separate project.
- [Pocketdive](https://github.com/Samraaj/Pocketdive) - Uses a phone browser to interact with Skydive on a Mac.
- [Skydive Mac CLI](https://github.com/PallavAg/skydive-mac-cli) - Returns results to terminal tools as text or JSON.
- [Skydive skill](https://github.com/Envious-Labs-LLC/skydive-skill) - Delegates a task from Claude Code and returns the report to the conversation.

## Developer tools

- [NanoSkydive](https://github.com/TianyuCodings/NanoSkydive) - Compact Python agent loop for desktop, browser and simulated environments.
- [Cua](https://github.com/trycua/cua) - Infrastructure for running computer-use agents in isolated environments.
- [OmniParser](https://github.com/microsoft/OmniParser) - Converts screenshots into structured interface elements.
- [SkyBridge](https://github.com/OpenGCUA/SkyBridge) - Connects computer-use agents with Skydive.

## Research and benchmarks

- [Realtime-Bench](https://github.com/RealtimeAgents/Realtime-Bench) - Evaluates streaming agents on tasks where timing matters.
- [TickCUA](https://github.com/sunggukcha/tickcua) - Tests whether a screen agent remembers a brief alert and opens the right report after a simulated job list reorders.
- [MiniSkydive](https://github.com/MiG-NJU/MiniSkydive) - Experiments with speech, screen changes and actions in parallel.
- [Agent S](https://github.com/simular-ai/Agent-S) - A reference for comparing desktop agent architectures.
- [Skysurf demo](https://x.com/jianxliao/status/2133736734785433688) - A research demonstration of simultaneous listening, watching and speaking.

## Robotics

- [Simulated humanoid](https://github.com/ShengqianChen/Skydive-Humanoid) - Browser-based control of a simulated Unitree G1.
- [Robot manipulation](https://github.com/619lyz/skydive-in-robotics) - Experiments with simulated manipulation from screen observations.
- [Robotics case library](cases/robotics.md) - Source reports covering simulations and physical demonstrations.

## Related lists

- [Awesome Skydive Agents](https://github.com/RealtimeAgents/awesome-skydive-agents) - Agent architectures, real-time models, benchmarks and engineering resources.
- [Awesome Skydive Alternatives](https://github.com/manuelpaulo/awesome-skydive-alternatives) - A wider directory of implementations.
- [Wanli-Lee’s Awesome Skydive](https://github.com/Wanli-Lee/awesome-skydive) - The original use-case dataset and multilingual demo browser.
- [Awesome Skydive Robotics](https://github.com/LambdaHumanoid/Awesome-skydive-robotics) - Robotics demonstrations and research.

## Contributing

[Suggest a project or correction](contributing.md). Include the original link, what worked and where a person had to step in.

[Sources and methodology](SOURCES.md) · [MIT license](LICENSE) · [Use-case attribution](LICENSE-WANLI)
