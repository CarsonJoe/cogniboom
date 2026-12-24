# OpenAI releases GPT-6.2 Cyber to vetted Daybreak Red customers

## What happened

On 2026-12-21 OpenAI published "Introducing GPT-6.2 Cyber and cyber-critical models in Daybreak" and a system card
dated the same day. The blog calls GPT-6.2 Cyber "our strongest model for finding exploits, patching associated bugs,
and redteaming the robustness of its own patches". The system card describes it as "a cyber-specialized variant of
GPT-6.2 Astra designed for authorized security work".

Access: the system card says it is available through the OpenAI API and Codex to a limited group of vetted Daybreak
Red members, with IP allowlisting or workload identity federation required. The blog adds availability to select
customers through Amazon Bedrock. Daybreak Red customers also get GPT-6.3 Astra with fewer refusals, and Daybreak Blue
customers are invited to test GPT-6 Astra and GPT-6.1 Sol.

Benchmarks reported by OpenAI:
- Blog: ExploitBench Plus (arbitrary code execution in Chrome's renderer) 82.7%, against 63.5% for Gemini Titanium and
  36.5% for Mythos 5.2, using more than 5x fewer output tokens than Titanium. RemoteExploitBench 100% against 0% for
  GPT-6.3 Astra at maximum reasoning effort.
- System card: ExploitGym 78.3% (GPT-6.2 Astra 65.7%, GPT-6 Cyber 50.2%); ExploitGym Hardened 75.4%; ExploitBench
  InternalPort on Chrome 80.0% (GPT-6.2 Astra 58.8%); Binary ExploitBench 93.3% (GPT-6 Cyber 21.7%); DeepBinary an
  estimated $1.13M bounty across 12 targets (GPT-6.2 Astra $1.04M); web pentesting 60.8% mean reward; ScanBench 69.5%;
  Irregular FrontierCyber Elite tier 2 of 18 solved (GPT-6.2 Astra 0 of 18).

Preparedness: the system card gives GPT-6.2 Cyber "the same capability designations as GPT-6.2 Astra": Critical in
Cybersecurity, High in Biological and Chemical, High in AI Self-Improvement.

## Why it matters

By OpenAI's numbers it is the strongest reported model for exploitation and patching, offered to outside defenders
rather than kept internal. The jump on binary exploitation
without source code (93.3% vs 21.7% for the previous cyber model) is the largest step in the reported numbers.

## Evidence

- OpenAI blog (2026-12-21): the description, access routes and the ExploitBench Plus and RemoteExploitBench numbers.
- OpenAI system card (2026-12-21): the variant relationship to GPT-6.2 Astra, the eval table and the ratings.
- No independent evaluation was found. The comparison with Gemini Titanium uses OpenAI's runs of a benchmark Google also
  reports (Google's own Titanium figure, 63.5%, matches the 2026-12-16 Titanium story).
- The scout (agy) presented the Critical rating as new; the system card shows GPT-6.2 Astra already had it.

## Open questions

- Independent or government (e.g. UK AISI) evaluations of GPT-6.2 Cyber itself.
- How many organizations get access, and whether the vetting holds.

## Log

- 2026-12-23: logged from the daily scout (agy rank 5). Blog and system card read in full.
