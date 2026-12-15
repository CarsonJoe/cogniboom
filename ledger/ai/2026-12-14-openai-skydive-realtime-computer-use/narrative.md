# OpenAI releases Skydive, real-time voice-driven computer use in ChatGPT for Mac

## What happened

On 2026-12-14 (X post at 19:24 UTC, with a 2 min 20 s demo video) OpenAI announced Skydive, "a new interface for your computer": the user speaks or types a request and the model sees the screen, clicks and types.

- **How it works** (OpenAI announcement): instead of the screenshot-act-screenshot loop of ChatGPT's existing computer use, Skydive "sends a live video feed of the entire desktop" to the model, and speech "goes straight into the model as a stream of audio tokens". It can point at controls or use its own cursor, and draw overlays and annotations. The Decoder reports OpenAI "rebuilt computer use from the ground up", including serving infrastructure and client software.
- **Model**: the announcement credits "the GPT-6 model family" without naming a model; the system card changelog (2026-12-14) says Skydive is "powered by GPT-6.1 Terra". TechCrunch says it needs "a highly capable model like Astra"; we go with OpenAI's system card.
- **Speed** (OpenAI, not independently measured): headline "over 10x faster" than ChatGPT's existing computer use. Measured as how quickly the model sees new information and clicks on it: 17x faster on the Default tier and 26x on the Fastest tier, against the same model (GPT-6.1 Terra on the Fast tier) in existing ChatGPT computer use. On OSWorld 2.1, about 2 minutes per task versus 11 before (over 5x), with "similar" accuracy (no number given); OpenAI cites a reported median human time of 1.6 hours per task. TechCrunch reports Fastest mode can click about 300 times a minute. The Decoder notes it "isn't always faster", since it waits on slow apps and sites. TechCrunch's "17x faster than its existing Voice offering" conflicts with OpenAI's stated baseline.
- **Availability** (announcement, help center): ChatGPT desktop app for macOS only; Pro users (Pro 100/200/500) outside the EEA, UK and Switzerland, and Business Premium seats globally; not Plus or Business Standard. Windows and the remaining regions "soon". It draws on ChatGPT and Codex usage limits, including while only listening. If the whole allowance went to Skydive: Pro 100 5 h/week, Pro 200 10 h, Pro 500 25 h (Default) or 2.7 h (Fastest, Pro 500 only), Business Premium 5 h.
- **Controls and safety** (announcement, help center): moving the mouse takes over, Esc twice stops; user input is prioritized over agent input; it pauses a few seconds before actions such as sending a message or permanently deleting files. Real-time safeguards check what it is about to say or do and can block it; TechCrunch describes a probe on the model's internal activations that flags possible misbehavior for review by a second reasoning system. OpenAI says it does not keep screen video or microphone audio and does not train on Skydive data; if a safety check flags something it may keep a transcript, a text summary of the screen and an action record.

## Why it matters

Computer-using agents already existed, in ChatGPT and elsewhere, but a screenshot loop made them slow. Skydive moves to continuous video and audio input and claims an order-of-magnitude latency cut at similar accuracy. That makes conversational, real-time operation of a desktop a mass-market product feature rather than a slow background agent.

## Evidence

- **OpenAI announcement** (opened 2026-12-14): the design, speed figures, OSWorld 2.1 times, availability, usage limits and safeguards above. Self-reported; no accuracy figures or measurement protocol beyond the description.
- **GPT-6.1 Terra system card, Skydive appendix** (opened 2026-12-14): the changelog line naming GPT-6.1 Terra was read verbatim. The appendix's safety tables were only read through an extracted summary and are not relied on here. That summary reports safety results at parity with the Codex harness, red-teaming by 18 people over about 400 hours, and safeguard recall figures. Re-read the archived copy before citing any of these numbers.
- **Help center "Using Skydive on your Mac"** (opened 2026-12-14): setup (Screen Recording and Accessibility permissions, Control+Space shortcut), Action speed and Model speed settings, plan eligibility, usage accounting, and the no-retention, no-training statement.
- **TechCrunch** (Tim Fernholz, 2026-12-14): demo run by OpenAI engineers; describes the two-stage safety system; quotes OpenAI's Ari Weinstein that it is a "bit compute-intensive to run". Says the main advance is combining OpenAI's existing computer-use and voice products.
- **The Decoder** (Matthias Bastian, 2026-12-14): restates OpenAI's figures and help-center limits and adds the caveat about waiting on slow apps.
- No independent benchmark or hands-on evaluation found yet.

## Open questions

- Independent measurements of speed and accuracy (OSWorld 2.1 success rate, real-world latency) would move this to `replicated`.
- The full Skydive safety appendix numbers need checking against the archived copy.
- Windows and EU/UK availability, and any measured uptake.

## Log

- 2026-12-14: logged from an owner lead (OpenAI X post). Read the post via fxtwitter, the OpenAI announcement, the system card appendix, the help center article, TechCrunch and The Decoder. Searched the ledger (INDEX, entry/narrative text, semantic search): no earlier Skydive or computer-use story and no GPT-6.1 Terra story, so no links. Closest neighbor is GPT-6.3 Astra (2026-12-11), but no source says Skydive builds on it.
