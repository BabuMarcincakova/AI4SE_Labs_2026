# Assessment by human lecturer

# Week 03 Prompting
- Awarded: 5b out of 5b
- Commentary: Breakdown below

## Task 1
- Awarded: 1b
- Commentary: CoT is a nice choice, differing from frameworks that only prescribe prompt sections; you may be interested in think tags or few-shot as well

## Task 2
- Awarded: 1b
- Commentary: seems like CoT really suits your environment (CoT was mostly most time- and token-consuming, with best accuracy for other students), at least for this task; violin plots of individual token/time consumption might have been interesting

## Task 3
- Awarded: 1b
- Commentary: a weighted sum/average aggregate is a good idea when you're balancing several metrics; the painful part is getting the weights right - maybe PCA could possibly help

## Task 4
- Awarded: 2b
- Commentary: the statistical test usage is nice; in most scenarios, it is good to test data normality first, and decide on parametric vs. non-parametric tests

# Week 04 Requirements
- Awarded: 5b out of 5b
- Commentary: Breakdown below

## Task 1
- Awarded: 5b
- Commentary: great that you include the architecture visualisation; good that you cap iterations; deterministic validation is nice; nice that one node detects issues and a different one fixes them; discard items seem like LLM-generated ideas and claims about the data rather than identified requirements in the data; careful about relation between input/output path (parent.parent), this might cause more trouble than it solves for you; in deterministic deterministic_validate, it would be better to communicate the need to retry rather than emitting value error
- Breakdown:

| SPEC | IS_MET | POINTS | COMMENTARY |
|---|---|---|---|
| ANS1. At least 3 agentic (LLM-invoking) nodes | Yes | 0.4 | |
| ANS2. At least 1 deterministic (non-AI) node | Yes | 0.4 | |
| ANS3. At least 1 feedback loop | Yes | 0.4 | |
| ANS4. At least 3 different LLM models | Yes | 0.4 | |
| ANS5. Implemented in Python's LangGraph framework | Yes | 0.4 | |
| OS1. Single structured document | Yes | 0.33 | |
| OS2. Unique identification of each requirement | Yes | 0.33 | |
| OS3. No (semantically) duplicate requirements | Yes | 0.33 | |
| OS4. Tracing - for each requirement, from which input documents was it derived? | Yes | 0.33 | |
| OS5. Each requirement should have a short descriptive name and a paragraph-long explanation | Yes | 0.33 | |
| OS6. Each requirement should have assigned its priority; priority scale should be explained in the document | Yes | 0.33 | |
| OS7. Consistency across requirements - consistent language and vocabulary, no semantically contradictive/conflicting requirements | Yes | 0.33 | |
| OS8. Completeness - Make sure not to ignore requirements from the input documents | Yes | 0.33 | |
| OS9. Blacklist - if an identified requirement is discarded because it is confiting, or nonsensical, it should also be recorded in separate section with explanation why it was discarded | Yes | 0.33 | |

# Week 05 Designing
- Awarded: 4.5b out of 5b
- Commentary: Breakdown below

## Task 1
- Awarded: 1.5b
- Commentary: your conversation went way beyond high-level architecture proposals, deep-diving into great detail (which, of course, can inversely influence the high-level architecture) and covering many aspects of each architecture, it is hard to tell apart LLM's initiative and your involvement, but given the different aspects covered, I believe you were majorly involved (beyond the explicitly communicated remarks e.g. about two critical issues in the design); some parts like GDPR, domain model, bottlenecks, JWT, routing are quite specific and unique, nice

## Task 2
- Awarded: 1b
- Commentary: your ADR is greatly detailed, I particularly endorse the attention that was given to alternative architectures, plus the extra sections like risks, implementation strategy, and some SQL proposals; however, the final decision does not feature reasoning - concise, explicit explanation on why the final architecture was selected - I could read of its pros/cons and implications, and make my expection of why it was selected, but your ADR as it is does not tell me why the people who made the decision made this exact decision at the time, which is a crucial part of ADRs 

## Task 3
- Awarded: 2b
- Commentary: great that you were able to observe improvements in effort needed (less prompts, maybe even less detailed?) and some aspects of output quality; the shortcomings can be mitigated by further refining the skill; the point of skill is to save you effort of walking the path you already walked once, so that walking it again comes with less hurdles and effort; the skill captures a greatly detailed workflow, I particularly appreciate the 7. Iterate and record plus output discipline parts; cool that you include additional materials to the skill - template, very comprehensive quality checklist (quite a standout); note that skill can also feature runnable code for deterministic quality checks (where it makes sense, of course); the habit of storing completed (complex) tasks/sessions as skills and reusing them can help you create your own personal toolbox you can rely on