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
