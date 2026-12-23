# OpenAI releases GPT-Live-1.2, a voice model that listens, speaks and watches live video at the same time, as ChatGPT's default voice

## What happened

On 2026-12-18 OpenAI published "Introducing GPT-Live-1.2 with full-duplex video". GPT-Live-1 introduced full-duplex
audio (listening while speaking). Version 1.2 extends that to video: the model can listen, speak and see at once,
through the phone camera or a shared screen. Other additions are screen sharing and a `speech_eagerness` API parameter
for response pacing. OpenAI says instruction following and reasoning are "much better" than earlier versions, without
giving numbers.

Availability: default voice model for Plus, Pro, Business and Enterprise users in ChatGPT. It also powers voice in Codex
and Dots. Free and Go users get "GPT-Live-1.2 Quip". Live video and screen sharing are on iOS and Android for paid tiers.
Advanced Voice was retired earlier in December. ChatGPT now has 41 voices in 11 languages, and the API has 40.

OpenAI says GPT-Live-1.2 "scored higher than or tied every other model we evaluated on 4 out of 5 video benchmarks" and
higher than every other model on 4 of 5 voice benchmarks. The only figure in the text is 50.6% on the WEB+EGO subset
of ProactiveVideoQA. Customer reports (Fin, HubSpot, Sable) are self-reported.

## Why it matters

A real-time multimodal assistant that watches and talks continuously, without turn-taking, is now the default voice
experience for paid ChatGPT users. Camera input in voice mode existed before. The new part is full-duplex video.

## Evidence

- OpenAI's launch post (read 2026-12-22) is the only source. All benchmark claims are OpenAI's own. A linked system card
  was not read.

## Open questions

- Independent evaluations on the video and voice benchmarks would move this to `corroborated`.

## Log

- 2026-12-22: daily scout. Found by codex (rank 5). Read OpenAI's post.
