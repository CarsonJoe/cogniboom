# Claude, prompted by a PhD student, runs its own TESS archive search and finds dwarf planet candidate TESS TNO-2

## What happened

On 8 December 2026 Anthropic published a write-up by Nolan Koblischke, an astrophysics PhD student at the University of Toronto who studies galaxies and had never searched for a dwarf planet. About a week before 16 November (Wikipedia says 9 November) he asked Claude Fable 5.2, released in early November, to search public telescope archives for Planet Nine, or failing that for any bright dwarf-planet candidate. Per the write-up:
- Claude wrote its own shift-and-stack software. It put most of its effort into subtracting starlight and tested the code on fake objects injected into real images.
- Claude chose fields in the northern Milky Way and tried up to 25,000 trial paths per patch.
- In just under five hours it found an exceptionally bright candidate in a December 2019 TESS field. It then re-detected the object in TESS images from 2022 and 2023, in Zwicky Transient Facility data, and at predicted positions in Pan-STARRS images from 2010–2014.
- Mario Jurić suggested checking more archives. That turned up a Subaru Hyper Suprime-Cam image from 3 December 2019 showing the object where the orbit predicted. The write-up calls this the strongest evidence, because the orbit was not fitted to it. Isaac Newton Telescope (IGAPS) images were also used.
- Estimated diameter is 700–900 km depending on albedo: about 700 km at albedo 0.11, about 910 km at 0.08 (the MIT figure). That is about a third of Pluto's diameter and roughly 20th by size among known dwarf planets and candidates. At aphelion it is nearly twice as far from the Sun as Pluto.
- Planet Nine was not found.

On 16 November Koblischke saw that an MIT team led by Te Han had posted the same object as "TESS TNO-2". Their paper, arXiv 2611.18452, was submitted 13 November 2026 by Te Han, Jeroen Audenaert, Avi Shporer, Daniel Muthukrishna and George R. Ricker. It reports a blind search of TESS full-frame images from July 2018 to November 2026 that found eleven new TNOs and eight candidates, with diameters of about 120–910 km at albedo 0.08. Anthropic says the MIT team used Claude models and Codex for code and figures, but AI did not drive their search. Five of Koblischke's Subaru and INT observations were not in the MIT data. Adding them made the orbit fit about four times more precise. MIT invited him to co-author, though arXiv v1 does not list him yet. He submitted the measurements to the Minor Planet Center.

Wikipedia (article "2010 WD81", reached via TESS_TNO-2) reports the following. The MPC gave the object the provisional designation 2010 WD81 on 10 December 2026 in MPEC 2026-X162, crediting Han et al. and Koblischke. H = 3.62 ± 0.30 (JPL SBDB). a = 62.645 au, e = 0.451, i = 16.4°, q = 34.39 au, aphelion about 91 au, in 1:3 resonance with Neptune. The observation arc is 13.1 years, back to Pan-STARRS on 17 November 2010. I could not open the MPEC or the SBDB record myself.

## Why it matters

A ~800 km trans-Neptunian object is a solid find. Few that bright remain undiscovered: the write-up cites an estimate of about three more away from the Milky Way band. On its own it would be a strong result in solar-system astronomy, much like 2017 OF201. What is new is the AI's role: a model given one prompt chose the fields, built and validated the pipeline, ran the search and confirmed the object across surveys, for someone with no background in the field. The write-up credits its brute-force path search, and says Rice and Laughlin (2020) might have caught the object with more trial paths. The limit on the claim is that conventional human-led work found the same object independently and published first, so the AI sped up and refined the result rather than producing something people could not reach.

Anthropic places this alongside amateurs using Claude to find exoplanet candidates (Nature news) and OpenAI's similar distant-planet search, neither of which is in the ledger yet.

## Evidence

- Anthropic write-up (opened 2026-12-10): the account of the process and numbers above. It is first-person from Koblischke and has no code or data links.
- arXiv 2611.18452 abstract (opened 2026-12-10): independent detection of the object (and ten others) by MIT using TESS plus archival ground-based images. The abstract does not name TESS TNO-2. I could not extract the PDF body, so the link between "TESS TNO-2" and this paper comes from Anthropic and Wikipedia.
- Wikipedia: designation, orbit, and MPEC credit to both teams. These are second-hand until the MPEC is opened.
- The object's existence is therefore confirmed independently (MIT; MPC designation as reported). The account of what Claude did by itself is Koblischke's and Anthropic's alone.

## Open questions

- Release of Claude's search code and logs, which would let others check the "autonomous" account.
- A revised arXiv version listing Koblischke, and the MPEC text itself.
- Thermal or radio measurements to pin down albedo and diameter. The MIT range for albedo 0.04–0.25 is about 520–1300 km.

## Log

- 2026-12-10: logged from the owner's link (Anthropic X post, 8 Dec, 6.1M views). Read the Anthropic write-up, the arXiv 2611.18452 abstract and Wikipedia. Logged as a capability story about the AI-run search. The MIT 11-TNO paper is not a separate entry yet. If it is logged later, link it as `same_topic`.
