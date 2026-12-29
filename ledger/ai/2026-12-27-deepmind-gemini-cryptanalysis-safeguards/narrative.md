# Google DeepMind adds safeguards and a policy ban on using Gemini to break widely used cryptography

## What happened

On 2026-12-27 Google DeepMind posted "Dedicated cryptanalysis safeguards for Gemini". It says:
- safeguards are rolling out on "our latest Gemini models (presently Carbon and Neon)" to block using them to break
  widely used cryptographic schemes, weaken their hardness assumptions, or narrow complexity-class gaps in ways that
  affect cryptography;
- the Generative AI Prohibited Use Policy will be updated to say explicitly that using the models to reduce the
  security of widely used cryptography is prohibited;
- defensive security work, porting code to post-quantum cryptography, educational study of cryptanalysis and
  mathematical proofs (for example, Signal protocol verification with AlphaProof Code) stay supported;
- the change followed "extensive discussions with defenders and engagement with the U.S. government" and is
  "consistent with our existing restrictions" on cyberattacks and CBRN misuse;
- such guardrails "can occasionally result in unnecessary refusals", and Google expects them to affect "a limited
  number of very specific requests".

## Why it matters

It is the second frontier lab, after Anthropic on 2026-12-08 (2026-12-08-anthropic-cryptanalysis-usage-policy), to
restrict its models from cryptanalysis of deployed schemes, on the stated ground that AI is "rapidly accelerating the
risk of breaking widely used cryptography". Two labs treating AI cryptanalysis as a near-term threat to deployed
encryption is a signal about where they think model capability stands.

## Evidence

- DeepMind post (read 2026-12-28). It gives the reason above and says recent cryptanalysis progress "shows that some
  widespread cryptographic schemes are not as secure as previously thought against an attacker using AI or a quantum
  computer", which it says "prompted a December 2 advisory" from the NSA, CISA and the Office of the National Cyber
  Director urging faster post-quantum migration. Google "joined seven other AI labs and internet companies" in a pledge
  supporting that transition. That advisory and pledge are covered in
  2026-12-02-ai-classical-cryptography-weaknesses-pqc. No link is added: the post cites them as context, not as the
  basis for the safeguards, and it names neither Anthropic nor OpenAI nor any specific AI-found weakness.
- No capability measurements are given, so the threat level is Google's assertion.

## Open questions

- What Gemini Carbon and Neon can actually do in cryptanalysis, and what evaluation triggered the change.
- Whether OpenAI and other labs adopt similar restrictions.
- How often the safeguards refuse legitimate number-theory or complexity research.

## Log

- 2026-12-28: logged from the daily scout (claude rank 9). Read the DeepMind post. S4 signal; no link to the Anthropic
  policy or the 2026-12-02 story, since the post states no dependency on either.
