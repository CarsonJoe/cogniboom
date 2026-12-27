# OpenAI opens GPT-Ada to invited partners through Voyager, reporting it designs a 64-bit RISC-V core that beats a reference core

## What happened

On 2026-12-21 OpenAI introduced **OpenAI Voyager**, a program giving a "small group" of companies and research
organizations access to emerging capabilities, either using models directly or having OpenAI researchers run
experiments for them. Organizations apply through a contact form. The first model offered is **GPT-Ada**, usable in
Codex, the API and partner platforms. Its system card, "Addendum to GPT-6.3 Astra System Card: GPT-Ada" (published
2026-12-21), describes a limited, invitation-only preview for vetted enterprises with eligibility checks and extra
preview terms.

**Chip design (Voyager page).** GPT-Ada was given a written spec for a 64-bit RISC-V core (RV64GC, with the system's
data-sharing rules) and asked to outperform an out-of-order reference core within a fixed area budget. The
microarchitecture was "left up to the model", which wrote the RTL; EDA tools checked designs and estimated
performance, and correctness was compared against the Spike reference simulator. OpenAI's earlier version of this
evaluation used simpler 32-bit cores.
- "At maximum reasoning effort, 90% of designs from our model met all three criteria, outperforming the reference core
  on every held-out workload."
- Estimated throughput (instructions per clock × estimated max clock), averaged over passing designs: GPT-Ada 5.0x
  the reference core, GPT-6.3 Astra 2.1x, GPT-6.2 Astra 1.6x.
- A video caption says a GPT-Ada core "boots Linux and passes a memory test" in simulation.

**Other reported results (Voyager page).** SemiAnalysis GDPx: 37.1 in persistent mode vs 15.6 for Claude Fable 5.2.
A Codex agent team using GPT-Ada raised GPT-6.3 Astra serving throughput by more than 30% at comparable latency.
SemiAnalysis-validated claim that its inference code could cut a $100M hardware bill to as little as $28M. Internal
demos include a JavaScript engine in Rust built by ~70 agents (99,162 tests, pass rate 8% → 100%, >98%
conformance) with an engineer setting the tests and initial design. Partner quotes from AMD, Shopify, Epic Games,
Higgsfield, Diode Computers and Mazda (a candidate model cut CX-5 simulated drag 9.3%).

**Preparedness (system card).** "GPT-Ada meets the Critical threshold for Cybersecurity capabilities, the High
threshold for Biological and Chemical capabilities, and the High threshold for AI Self-Improvement capabilities." It
does not meet the bio Critical design thresholds on the card's table, and is Tier 1 for loss of control under
OpenAI's governance framework. These are the same tiers GPT-6.2 and GPT-6.3 Astra already carried.

## Why it matters

The chip-design result is a large step on a demanding engineering task: from 2.1x to 5.0x a reference out-of-order
core, with the model making architectural choices. OpenAI is also changing how it ships frontier capability, giving
its strongest model to vetted partners first rather than releasing it broadly.

## Evidence

- Voyager page (read in full, 2026-12-21) and the GPT-Ada system card (first ~40k characters read verbatim, the rest
  via a summary). All numbers are OpenAI's or its partners'; SemiAnalysis is cited by OpenAI for GDPx and the cost
  claim, but its own report was not opened.
- Throughput is an estimate from simulation, not measured silicon; the page gives no area or clock figures.
- No independent evaluation exists yet; access is invitation-only.
- Futurum (Brendan Burke, 2026-12-23, analyst opinion) argues the task is "a solved CPU design problem": open-source
  RV64GC out-of-order cores that boot Linux, such as Berkeley's BOOM (first published 2015), have existed for about a
  decade. It notes the 5.0x multiplies simulated IPC by an estimated clock, not post-layout timing, and that OpenAI
  "disclosed no synthesis results, no post-layout timing, no process node, no power figure, and no tapeout" and did
  not name the reference core. The hard, unsolved part is the backend (synthesis, place-and-route, timing closure,
  signoff). It also says Claude Opus 5.6 tops the GDPx chip-design leaderboard at 61.0% against GPT-Ada's 37.1%.

## Open questions

- Will any partner or evaluator publish independent results (raising verification to `corroborated`)?
- Will a GPT-Ada-designed core be taped out and measured?
- When, if ever, does GPT-Ada become generally available?

## Log

- 2026-12-21: logged from the daily scout. codex submitted the chip-design capability (rank 1) and the Voyager release
  (rank 3) separately; both rest on the same launch page and are one story. agy (rank 4) found the same launch.
  Read the Voyager page and part of the system card.
- 2026-12-26: found again by codex (release and RISC-V core as two candidates), agy and claude. Read Futurum's
  critique (above). Kept S5 and `claim`: it disputes how impressive the task is, not OpenAI's numbers. The GPT-Ada
  physics post (Craig's chiral lattice work) is its own story, 2026-12-21-craig-gpt-ada-chiral-lattice-gauge-theories.
