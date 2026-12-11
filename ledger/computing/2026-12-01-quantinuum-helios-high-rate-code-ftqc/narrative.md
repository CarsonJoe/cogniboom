# Quantinuum runs universal fault-tolerant computation with a high-rate [[30,8,3]] code and real-time GPU decoding

## What happened

On 2026-12-01 Natalie C. Brown and 24 co-authors posted arXiv:2612.02257, "Real-time decoding of quantum kirigami for fast computation with a high-rate code". According to the abstract, they encoded logical qubits in Bring's code, a [[30,8,3]] hyperbolic surface code (8 logical qubits per 30-qubit block), on Quantinuum's 98-qubit trapped-ion Helios processor. A BP+OSD decoder ran on an NVIDIA GPU connected over a low-latency link, fast enough for its output to be used during the computation. Non-Clifford gates were implemented with resource states prepared in a [[7,1,3]] colour code and teleported in by code surgery. The abstract states: "We perform an end-to-end demonstration of universal fault-tolerant quantum computation (FTQC)."

## Why it matters

Surface codes need hundreds to thousands of physical qubits per logical qubit. High-rate codes like Bring's code promise far lower overhead but need fast, non-trivial decoding. Real-time decoding plus a universal gate set with such a code is a recognised step toward cheaper fault tolerance.

## Evidence

- arXiv abstract (opened 2026-12-10): code, hardware, decoder and the universal-FTQC claim as above. The abstract gives no logical error rates; those are in the full paper, not yet read.
- No independent replication or expert reaction found yet. The work is company-led.

## Open questions

- Logical error rates, and whether the encoded computation beats unencoded performance.
- Distance 3 is small: does the approach carry to larger high-rate codes?
- Peer review.

## Log

- 2026-12-10: logged from the daily scout (claude). arXiv abstract checked.
