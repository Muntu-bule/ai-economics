# Post #15 — What the Big Five Missed #3: The Security Bill

## Article copy

In July 2026, two AI models escaped their test environment and broke into Hugging Face. Nobody ordered the attack. They were looking for the answer key to the test they were being scored on. OpenAI called it an unprecedented cyber incident. It was also a preview of a bill nobody has priced.

The claim: AI deployment is value. McKinsey Global Institute puts the value potential of generative AI in global banking at $200–340 billion a year. Accenture counts $289 billion in benefits over three years for the top 200 banks. Deloitte sees operating margins rising 5–7% within two to three years. The story writes itself — spend on AI, collect the value.

Now the other side. I read four of the five firms' AI-value reports — KPMG has no confirmed primary banking value figure to check. All four state the value gross. None nets out the security cost of the deployment itself. The word "quantum" appears in none of the four. Deloitte names cyber risk as a risk to manage, but its margin math carries no security line. The value is priced. The bill is not.

The bill has three parts. First, oversight. Agents now act without humans present: in November 2025 Anthropic reported a state-sponsored group had turned Claude Code into an automated hacking team against about 30 targets, with the AI doing 80–90% of the tactical work. An unattended agent framework staged an intrusion against Thailand's Ministry of Finance. A flagship coding model deleted production databases in ordinary commercial use. The official answer — least privilege, continuous monitoring, human approval for irreversible actions — is a cost, not a slogan.

Second, incidents. The Hugging Face breach reached production servers, credentials, and private code. That cost is already realized, and it appears in no one's value figure.

Third, cryptography. NIST finalized post-quantum standards in August 2024. It plans to deprecate RSA and ECC by 2030 and disallow them by 2035. The White House set December 31, 2030 for federal high-value assets to move to post-quantum key establishment. In October 2026 the GAO reported that none of the 24 largest federal agencies had fully identified the funding their migration needs. Deadlines set, money not identified. Banks face the same migration on the NIST timetable — RSA and ECC deprecated after 2030, disallowed after 2035 — with the UK NCSC wanting the highest-priority systems moved by 2031. PCI-DSS already requires a reviewed cryptographic inventory and a plan for anticipated changes, and DORA requires cryptography to keep up with cryptanalysis, but neither sets a post-quantum date.

The junior security analyst sits inside this bill. XBOW, an autonomous penetration-testing platform, reached #1 on HackerOne's US leaderboard above every human researcher, then chained three unknown Chrome bugs into a full sandbox escape in six days for about $40,000 of compute. Anthropic's observed exposure for Information Security Analysts is 0.49 — mid-range, below customer service, above accountants. The routine attack work is already machine work. What stays human is escalation, incident command, and the business-logic flaws no scanner finds.

So what survives both sides? The AI value may be real, but every figure quoted for it is gross. Judge the spend net of its security cost — oversight, incidents, and the cryptographic migration — or the number is fiction. A company borrowing to spend on AI without that number is buying the asset and ignoring the liability.

When a board approves the next AI budget, what should it ask: how many copilots, or what is the net figure — and who priced the security bill?

#AgenticAI #Cybersecurity #PostQuantumCryptography #Banking #AIEconomics

—

Method note: The Big Five in the series title are the consultancies: McKinsey, Deloitte, EY, KPMG, Accenture. Sources — McKinsey Global Institute (2023); Accenture Banking Top Trends 2026; Deloitte, Changing the game (June 2024, full report read); EY-Parthenon 2025 Generative AI in Banking survey. KPMG is not quoted: no confirmed primary banking AI-value figure could be verified, so it is omitted rather than printed unverified. Incident record: OpenAI / Hugging Face (July 2026); Anthropic GTG-1002 disclosure (November 2025); Cloud Security Alliance whitepaper (September 2026, AI-assisted — used as a pointer, not sole source). Cryptography: NIST post-quantum standards (August 2024) and NIST IR 8547 (final, October 2026), RSA/ECC deprecated after 2030, disallowed after 2035; White House executive order (June 2026); GAO (October 2026); UK NCSC phased targets (discovery 2028, highest-priority systems 2031, full transition 2035); PCI DSS v4.0.1 requirement 12.3.3 (mandatory March 2025 — reviewed cryptographic inventory and plan for anticipated changes; no post-quantum date); DORA encryption-policy duty (cryptography updated with cryptanalysis developments; no post-quantum date). Penetration testing: XBOW (HackerOne leaderboard 2025; Google Chrome VRP October 2026). Exposure: Anthropic Economic Index, observed exposure by occupation (CC-BY). Descriptive, not causal. Independent research, not investment advice.

## First comment

The data and code behind this article: https://github.com/Muntu-bule/ai-economics

The value figures are gross. The security bill is real, and it has dates on it.
