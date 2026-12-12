# USTC's Zuchongzhi 3.2 runs a full set of surface-code logical Clifford operations on superconducting qubits

## What happened

A 147-author team led from USTC (Pan Jianwei, Zhu Xiaobo, Peng Chengzhi, Chen Fusheng and others, with Chen Jianxin's group at Tsinghua) posted "Surface code logical operations on a superconducting quantum processor" to arXiv on 2026-07-01. On the 107-qubit Zuchongzhi 3.2 processor they ran distance-3 rotated surface-code patches with multi-round syndrome extraction, neural-network decoding and no post-selection, and demonstrated merge and split, patch expansion and shrinkage, domain-wall and kink-mediated code deformation, logical state routing, and logical CNOT, Hadamard and phase gates: together a Clifford-generating set, checked by logical state and process tomography. A USTC news item (2026-12-11, from Science and Technology Daily) says the paper is now published in Science and calls it the first complete set of surface-code logical operations on a superconducting platform.

## Why it matters

Fault-tolerant quantum computing needs logical qubits that can be operated on, not just stored. Lattice surgery and code deformation on surface codes are the standard route for superconducting machines, and this shows the full Clifford toolkit on one chip. Distance 3 is the smallest useful code, so this is an architectural step, not a useful fault-tolerant computer.

## Evidence

- arXiv 2607.01473 (v1 2026-07-01, opened 2026-12-11): operations above; the abstract gives no fidelities.
- USTC news (2026-12-11, opened 2026-12-11): Science publication; team; no paper title, DOI or fidelity numbers.
- A scout engine reported a two-qubit logical fidelity of about 64%; that number was not found in a source opened here.
- A forum post gives Science 394, 1115-1120, published 2026-12-04, DOI 10.1126/science.aek2102; not confirmed from Science itself.

## Open questions

- Logical gate fidelities and how they compare with physical-level operations.
- Scaling to distance 5+ with below-threshold error suppression during gates.

## Log

- 2026-12-11: logged from the daily scout (codex). Read the USTC release and the arXiv abstract. Dated to the preprint, when the result was first public. `ai_role: tool` for the neural-network decoder.
