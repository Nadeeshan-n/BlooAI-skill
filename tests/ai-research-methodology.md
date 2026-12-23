# Research methods and design rationale

| Practice | Primary reference and implementation |
| --- | --- |
| Journalism and corrections | [Reuters standards](https://reutersagency.com/about/standards-values/) prioritize accurate sourcing and transparent corrections. Keep dated evidence and recheck downstream copy. |
| Digital investigation | [Reuters Fact Check](https://www.reuters.com/fact-check/about/) traces original sources and prefers public evidence. Record provenance, look for original artifacts and distinguish repeated reporting from independent checks. |
| Scientific reporting | [arXiv version help](https://arxiv.org/help/versions) documents version history. Check the exact paper, venue, methods and replication status. |
| AI release reporting | [OpenAI changelog](https://platform.openai.com/docs/changelog) provides a provider record of changes. Confirm current scope through product documentation, model cards and original artifacts. |
| Benchmark interpretation | [Stanford HELM](https://crfm.stanford.edu/helm/) provides evaluation scenarios and results. Use its approach to make conditions and metrics explicit. |
| Newsworthiness | The proposed Bloo rubric combines evidence quality and editorial usefulness. Keep scoring separate from verification and retain editor overrides. |
| Skill format | [Agent Skills specification](https://agentskills.io/specification) and [OpenAI skills guide](https://developers.openai.com/codex/skills/) support metadata-led discovery and on-demand references. |
| External research skill review | [Open Deep Research](https://github.com/BirgerMoell/open-deep-research/blob/main/codex_skill/open-deep-research/SKILL.md) uses a CLI and OpenAlex citation exploration. Its reference-expansion approach suits papers. Bloo uses direct evidence links within the session's retrieval tools and requires no CLI or OpenAlex dependency. |
