# Toolbox

Tools worth remembering, sorted by the job they do. 38 so far.

Asking an AI for help? Give it this link and say **check my tools first**; it finds its instructions in [CLAUDE.md](CLAUDE.md).

_This page is generated from [`tools/`](tools): edit a file there, not this page._

## 3D & mechanics

| Tool | What it does | Runs on | Cost, licence | Stage |
|---|---|---|---|---|
| [Joint Maker](https://github.com/RawMechatronicsOrg/generative-design-lab/tree/main/joint-maker) | Designs a strong 3D-printed joint between two beams, and picks how to lay it on the printer so that the layers hold<br>_Browser version: rawmechatronics.com/tools/joint-maker; the desktop version was made on Windows_ | browser, PC | free, MIT | saved |
| [Non-Planar OrcaSlicer Plugin](https://github.com/AnteDfff5/Non-Planar-OrcaSlicer-Plugin) | Slice non-planar layers (curved tops, tilted layers, conical, conformal, overhangs) in stock OrcaSlicer 2.5+ as a single-file plugin | Mac, PC | free, AGPL-3.0 | saved |
| [SolidCraft](https://github.com/tangency-labs/solidcraft) | Models exact 3D parts such as enclosures and mounts, by hand or by an AI through MCP<br>_Its geometry kernel is called solidcore; guide: flaviocopes.com/solidcraft_ | Mac, PC, browser | free, Apache-2.0 | saved |

## Electronics

| Tool | What it does | Runs on | Cost, licence | Stage |
|---|---|---|---|---|
| [Cuprio](https://cuprio.dev) | Turns a description into a circuit board: schematic, parts in stock, routing, checks and factory files<br>_Claude can drive it through its MCP server; designs are stored on their servers_ | browser, Mac, PC | first board free, then paid, closed source | saved |
| [USB Cable Tester](https://alvarop.com/2023/07/usb-cable-tester/) | A small board that shows which lines of a USB cable are connected, and finds charge-only cables<br>_Files: github.com/alvarop/usb_c_cable_tester; some known issues remain in v2.1_ | own hardware | cost of making the board, open hardware, licence not stated | saved |

## Design & diagrams

| Tool | What it does | Runs on | Cost, licence | Stage |
|---|---|---|---|---|
| [21st](https://21st.dev) | Gives React components, themes and screens of real websites that an AI agent can design with<br>_React and Tailwind: for a page without React, ideas only_ | browser | free plan, then paid, not stated | saved |
| [affectUI](https://github.com/flohoeller/affectui) | React components that show what AI agents do: tool calls, approvals, progress<br>_React 19 only: without React use it for ideas. Agent Tree, Trace Waterfall and Agent Inbox are paid_ | browser | free, some components paid, MIT | saved |
| [Anime.js](https://github.com/juliangarnier/anime) | Animates web page elements, SVG and canvas from plain JavaScript, with timelines<br>_Version 5 changed the API: examples for versions 3 and 4 may not work_ | browser | free, MIT | saved |
| [CTA Gallery](https://www.cta.gallery) | Shows call-to-action blocks of real websites | browser | free to browse, for viewing only | saved |
| [Designeer](https://designeer.xyz) | Collects design references, resources, tools and portfolios in one directory | browser | free to browse, not stated | saved |
| [Diagram Design](https://github.com/cathrynlavery/diagram-design) | Lets an AI agent draw clean diagrams (54 types) as one HTML and SVG file, in your own colours<br>_Read its code and PRIVACY.md before installing_ | Mac, PC | free, MIT | saved |
| [Emil Kowalski skills](https://github.com/emilkowalski/skills) | Gives an AI agent exact rules for motion, press states, gestures and small interface details, including when not to animate<br>_A set of 17 skills; plain CSS comes first, a motion library only when needed. Read in part, not run_ | Mac, PC | free, MIT | saved |
| [Footer](https://www.footer.design) | Shows footers of real websites | browser | free to browse, for viewing only | saved |
| [Frontend Design](https://github.com/anthropics/skills/tree/main/skills/frontend-design) | Makes an AI agent plan colours, type and layout for the subject first and avoid the usual AI-made look<br>_Text only, no scripts. Read, not run_ | Mac, PC | free, Apache-2.0 | saved |
| [Impeccable](https://github.com/pbakaus/impeccable) | Critiques, audits and polishes an existing interface with named commands and a detector of 63 typical AI design faults<br>_Downloads its own program; the optional hook runs after every edit without asking. Checks for updates online; anonymous usage data only after a yes (off: DO_NOT_TRACK=1). Read in part, not run_ | Mac, PC | free, Apache-2.0 | saved |
| [Juice-1](https://tryjuice.ai) | Turns a short text brief into a finished web page or app screen, pictures included<br>_Has an API and MCP; no data policy was found, so made-up content only_ | browser | prepaid credits, closed source | saved |
| [Konva](https://github.com/konvajs/konva) | Draws shapes on a web page that can be dragged, resized, clicked and exported | browser | free, MIT | saved |
| [Magic UI](https://github.com/magicuidesign/magicui) | Gives 150+ animated components and effects for landing pages<br>_React and Tailwind; demos at magicui.design_ | browser | free, MIT | saved |
| [Manim](https://github.com/ManimCommunity/manim) | Makes precise explainer videos of maths and physics from Python code<br>_Output is a video, not an interactive page. Needs Python 3.11 or newer_ | Mac, PC | free, MIT | saved |
| [Navbar Gallery](https://www.navbar.gallery) | Shows 600+ navigation bars of real websites, on desktop and phone | browser | free, for viewing only | saved |
| [React Bits](https://github.com/DavidHDev/react-bits) | Gives animated text, backgrounds and interactive cards for React<br>_React; demos at reactbits.dev_ | browser | free, MIT + Commons Clause | saved |
| [Refero Styles](https://styles.refero.design) | Turns the look of real websites into DESIGN.md files that an AI can follow | browser | free to browse, not stated | saved |
| [Remotion Skills](https://github.com/remotion-dev/skills) | Teaches a coding agent to make and render videos with Remotion: titles, captions, maps<br>_Remotion is not open source in the usual sense: read its licence before company use_ | Mac, PC | free for individuals and companies of up to 3 people, else paid, Remotion License; the skills repo states none | saved |
| [Scroll Shaders](https://scrollshaders.com) | Gives looping animated backgrounds (mesh, grain, glass, liquid metal) as code or video | browser | previews free, code paid, own licence | saved |
| [Scrolltide](https://www.scrolltide.co) | Gives animated React components, page sections and templates as prompts to paste into an AI | browser | some free, full library by subscription, closed source | saved |
| [Taste Skill](https://github.com/Leonxlnx/taste-skill) | Gives an AI agent an art direction for a new site and checks the result in a browser at several screen sizes<br>_Needs Node 22 and Chrome or Edge. The full version adds a hook at the end of each agent turn, the compact ZIP has none. Tools centre on Latin text: check Cyrillic fonts. Read in part, not run_ | Mac, PC | free, MIT | saved |
| [Uiverse](https://uiverse.io) | Gives ready buttons, toggles, loaders and cards in plain HTML and CSS<br>_Source: github.com/uiverse-io/galaxy_ | browser | free, MIT | saved |

## AI & agents

| Tool | What it does | Runs on | Cost, licence | Stage |
|---|---|---|---|---|
| [Addy Osmani's skills](https://github.com/addyosmani/agent-skills) | 26 skills and checklists for the whole life of software, from specification to monitoring, launch and removing old systems<br>_Some parts are for web pages and JavaScript. Includes optional hooks. Read in part, not run_ | Mac, PC | free, MIT | saved |
| [Concepts to borrow when writing AI skills](https://kevcltsai.github.io/vam-shared-maps/maps/ai_efficient_prompts.html) | Interactive map of 116 known concepts (premortem, blast radius, definition of done...) sorted by the mistake an AI makes, each with an instruction to paste<br>_English, Traditional and Simplified Chinese. The text is drawn by JavaScript: an AI reads it from the raw HTML in github.com/kevcltsai/vam-shared-maps (JSON block vam-map, file over 1 MB)_ | browser | free, viewer AGPL-3.0; map text: none stated | saved |
| [Context Mode](https://github.com/mksglu/context-mode) | Keeps large tool outputs out of a coding agent's context: stores them locally and returns only the part asked for<br>_Code of 2.2.25 read in part, not run: no telemetry found. Its sandbox is NOT a security sandbox (code runs with the user's full rights), and it keeps prompts and tool results in ~/.context-mode: not for private data_ | Mac, PC | free, Elastic-2.0 | saved |
| [Matt Pocock's skills](https://github.com/mattpocock/skills) | 39 small separate skills for coding with an AI agent: it questions the plan, finds hard bugs step by step, writes tests first, hands work over<br>_Each skill can be copied alone; some expect an issue tracker. Read in part, not run_ | Mac, PC | free, MIT | saved |
| [Ponytail](https://github.com/DietrichGebert/ponytail) | Makes a coding agent write the least code that fully solves the task, without cutting checks, error handling or security<br>_The idea is one short text (SKILL.md) that can be used without the plugin; the plugin adds hooks and a status band. Its numbers (half the code) are its author's own tests. Read in part, not run_ | Mac, PC | free, MIT | saved |
| [REA](https://github.com/morluto/rea) | Lets an AI agent take apart a finished program, Android app, website or firmware and explain how it works, with evidence<br>_Needs Node.js, and for native programs Ghidra (free), Hopper or IDA. Reads recorded network, USB and Bluetooth traffic only on Linux. Only for software you may examine. Documentation read in part, not run_ | Mac, PC | free, some analysis engines paid, MIT | saved |
| [Security Audit Skill](https://github.com/cloudflare/security-audit-skill) | Leads a coding agent through a security audit in phases, with each finding checked independently | Mac, PC | free, MIT | saved |
| [SkillSpector](https://github.com/NVIDIA/SkillSpector) | Scans an AI agent skill for malicious code, prompt injection and data leaks, and gives it a 0-100 risk score<br>_Needs Python 3.12 or 3.13. Run with --no-llm to keep file contents from going to a model; dependency names still go to OSV.dev_ | Mac, PC | free, Apache-2.0 | saved |
| [Superpowers](https://github.com/obra/superpowers) | Leads a coding agent through a whole project: questions, written design, plan, tests first, review after each task<br>_Starts by itself in every session and makes its steps mandatory; the thorough mode uses many subagents. A logo on its optional visual page reports the version (off: SUPERPOWERS_DISABLE_TELEMETRY=1). Read in part, not run_ | Mac, PC | free, MIT | saved |

## Home & Mac

| Tool | What it does | Runs on | Cost, licence | Stage |
|---|---|---|---|---|
| [AURA Switcher](https://github.com/klbk/aura-switcher-app) | Fixes text typed in the wrong keyboard layout<br>_Any such app sees every keystroke_ | Mac, PC | free, GPL-3.0 | tried |

## Fitness

| Tool | What it does | Runs on | Cost, licence | Stage |
|---|---|---|---|---|
| [TalktoFit 3D Exercises](https://github.com/cihataykas/talktofit-3d-exercises) | Shows 680 exercises as turning 3D figures with good form and common mistakes, to build into a page or an app | browser, phone | free, MIT | tried |

Nothing yet in: Other.

Stages: **tried**, **saved** (not tried yet), **rejected** (with the reason).
Links last checked: 2026-12-28.
