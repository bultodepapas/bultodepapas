<a href="https://bultodepapas.github.io/OpenRCsimulator/"><img src="assets/hero.webp" alt="Giuseppe Rojas. I put AI and automation to work inside real operations, and build the software and hardware around it. Background: a frame from OpenRC Simulator." width="100%"></a>

**AI solutions architect and delivery lead** in Bogotá, working remotely across the Americas. I have 15 years of running technology, teams and P&L. Most recently I cut a client's monthly financial close **from 40 hours to 8** with n8n automation. I also contribute code to [VoiceStudio](https://github.com/debpalash/VoiceStudio) and [EdgeTX](https://github.com/EdgeTX/edgetx).

[LinkedIn](https://www.linkedin.com/in/giusepperojas) · [Open-source record](https://bultodepapas.github.io/My-open-source-contributions/) · [YouTube](https://www.youtube.com/@giuseperojas) · [MakerWorld](https://makerworld.com/en/@bultodepapas)

<p align="center">
<a href="#ai-and-automation"><img src="assets/nav-ai.webp" alt="AI and automation: agents, workflows, testing" width="49%"></a>
<a href="#cybersecurity"><img src="assets/nav-security.webp" alt="Cybersecurity: access control and password auditing" width="49%"></a>
<a href="#software"><img src="assets/nav-software.webp" alt="Software: simulation and desktop tools" width="49%"></a>
<a href="#hardware"><img src="assets/nav-hardware.webp" alt="Hardware: aircraft, electronics, 3D printing" width="49%"></a>
</p>

## Open-source contributions

<!-- contributions:start -->
10 of my pull requests are merged into projects that other people run.

<a href="https://github.com/debpalash/VoiceStudio"><img src="assets/oss-voicestudio.webp" alt="VoiceStudio, a local AI voice studio" width="100%"></a>

**[VoiceStudio](https://github.com/debpalash/VoiceStudio)** · 137k stars · 5 merged. A local, open-source alternative to ElevenLabs.

- [Replaced permanent admin keys with scoped sessions](https://github.com/debpalash/VoiceStudio/pull/1528)
- [fix(dubbing): let users recover an unavailable clip selection](https://github.com/debpalash/VoiceStudio/pull/5055)
- [Stopped audio-duration checks from hanging forever](https://github.com/debpalash/VoiceStudio/pull/1162)
- [Stopped broken EPUB files from producing garbage text](https://github.com/debpalash/VoiceStudio/pull/1161)
- [fix(macos): reject invalid verification targets and detach mounted images](https://github.com/debpalash/VoiceStudio/pull/5057)

<a href="https://github.com/EdgeTX/edgetx"><img src="assets/oss-edgetx.webp" alt="EdgeTX, firmware for RC transmitters" width="100%"></a>

**[EdgeTX](https://github.com/EdgeTX/edgetx)** · 2.6k stars · 5 merged. The open-source firmware that runs on RC transmitters.

- [Added a widget that shows the trainer link status](https://github.com/EdgeTX/edgetx-sdcard/pull/285)
- [Let Lua scripts read whether the touchscreen is active](https://github.com/EdgeTX/edgetx/pull/7647)
- [Fixed equality between floats and integers in Lua](https://github.com/EdgeTX/edgetx/pull/7611)
- [Listed my Recovery QR widget, which finds a lost model by GPS](https://github.com/EdgeTX/lua-scripts/pull/64)
- [Made simulator number parsing independent of system language](https://github.com/EdgeTX/edgetx/pull/7613)

In review: [One automation harness for testing the simulator's interface](https://github.com/EdgeTX/edgetx/pull/7668); [Correct units for Betaflight pitch and roll sensors](https://github.com/EdgeTX/edgetx/pull/7612).

[See every pull request, including the ones that were closed](https://bultodepapas.github.io/My-open-source-contributions/)
<!-- contributions:end -->

## AI and automation

<a href="https://github.com/bultodepapas/OpenRCsimulator/tree/main/tools/testqueue"><img src="assets/test-fleet.webp" alt="Diagram: AI agents submit checks through MCP to a test queue, which runs them on Windows, Linux and macOS" width="100%"></a>

**[Test fleet for AI agents](https://github.com/bultodepapas/OpenRCsimulator/tree/main/tools/testqueue).** I build with AI coding agents, and this is how I check their work. They submit tests through MCP, and the queue runs them on shared machines without two sessions colliding. The [rules the agents follow](https://github.com/bultodepapas/OpenRCsimulator/blob/main/AGENTS.md) are public too.

**Client automation.** An n8n workflow across a client's reporting tools took the monthly close from 40 hours to 8.

## Cybersecurity

- **[Scoped admin sessions for VoiceStudio](https://github.com/debpalash/VoiceStudio/pull/1528).** I replaced permanent admin keys with sessions limited by scope. Merged into the project.
- **[Threat model for Dog-RGB](https://github.com/bultodepapas/Dog-RGB/blob/main/docs/cloud/threat-model.md).** It covers the collar's optional cloud service, with database access tests alongside.
- **[Hashtopolis deployment](https://github.com/bultodepapas/server-hashtopolils-Gius).** My fork of [Hashtopolis](https://github.com/hashtopolis/server), which spreads authorized password audits across several machines. I added automated Docker builds and fixed missing dependencies.

## Software

<a href="https://github.com/bultodepapas/OpenRCsimulator"><img src="assets/openrc-roll.webp" alt="A red and white aerobatic plane rolls over a river in Kyoto at sunset, inside the simulator" width="100%"></a>

**[OpenRC Simulator](https://github.com/bultodepapas/OpenRCsimulator).** A free RC flight simulator for Windows, Linux and macOS, in early alpha. It runs custom flight physics at 240 Hz, with a native C++ kernel inside Godot, and you can fly it with your own transmitter. [Download and fly](https://github.com/bultodepapas/OpenRCsimulator/releases/latest) or [read the architecture](https://github.com/bultodepapas/OpenRCsimulator/blob/main/docs/STACK.md).

<a href="https://github.com/bultodepapas/Dupli-Annihilator-G"><img src="assets/dupli.webp" alt="Dupli-Annihilator-G desktop app processing 1.5 million tokens" width="100%"></a>

**[Dupli-Annihilator-G](https://github.com/bultodepapas/Dupli-Annihilator-G).** A Rust desktop and command-line tool that removes duplicates from very large text collections, in memory or on disk. It also reads PDF and EPUB.

## Hardware

<table>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/bultodepapas/salamandra"><img src="assets/salamandra.webp" alt="Top-view engineering drawing of the Salamandra forward-swept flying wing" width="100%"></a>
<h3><a href="https://github.com/bultodepapas/salamandra">Salamandra</a></h3>
An open 3D-printed aircraft, in design. Every number is tagged as measured, derived, estimated or inferred, and 22 physical checks must close before anything is manufactured.
<br><br><sub>Python · design decision records · OpenSCAD</sub>
</td>
<td width="50%" valign="top">
<a href="https://github.com/bultodepapas/Dog-RGB"><img src="assets/dog-rgb.webp" alt="Two phone screens from the collar's web portal: activity dashboard and light modes" width="100%"></a>
<h3><a href="https://github.com/bultodepapas/Dog-RGB">Dog-RGB</a></h3>
A smart dog collar prototype with GPS, LEDs and its own Wi-Fi portal. It needs no cloud account. The firmware is tested in CI and in a hardware simulator.
<br><br><sub>C++ · ESP32-S3 · PlatformIO · Playwright</sub>
</td>
</tr>
</table>

<a href="https://github.com/bultodepapas/Airboat-3dprinted"><img src="assets/airboat.webp" alt="The purple 3D-printed airboat with its nitro engine, floating at the edge of a lake" width="100%"></a>

**[Nitro airboat](https://github.com/bultodepapas/Airboat-3dprinted).** A 3D-printed RC boat with a nitro engine, designed from scratch, built and tested on water. [Watch the build](https://www.youtube.com/watch?v=1c26_-3BvKA).

## Background

- **Now:** AI solutions and delivery consulting, and teaching applied AI at Innovaitors.
- **Before:** co-founder and CTO of IRACA, an infrastructure-hosting business with about USD 2.5M in sales over two years. Earlier I founded and ran logistics and consumer companies.
- **Studied:** industrial engineering and business administration, Universidad de los Andes.
- **Work with:** LLM agents, RAG, structured outputs and guardrails; n8n; Ollama, llama.cpp and vLLM; Python, C++ and Rust; Docker, Kubernetes and Proxmox.

I'm open to remote roles in AI implementation, solutions architecture and technical program management. [Message me on LinkedIn](https://www.linkedin.com/in/giusepperojas).
