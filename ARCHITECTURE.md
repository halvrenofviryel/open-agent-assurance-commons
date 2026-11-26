# OAAC architecture

## Public-interest workflow

```mermaid
flowchart LR
    U["Person or small organization"] --> Q["Bounded assurance question"]
    Q --> R["Existing runner or imported record"]
    R --> O["Source observations"]
    O --> CPP["CPP source capsule and preservation check"]
    O --> A["Optional AIREP runtime records"]
    CPP --> C["OAAC review case"]
    A --> C
    C --> X["Challenge or disagreement"]
    C --> D["Human decision"]
    X --> D
    S["Subject, tool, or contract revision"] --> K["Recheck request"]
    D --> K
    K --> R
```

OAAC starts where evidence production and claim preservation stop. It gives a
user a durable review history: the question asked, evidence references, limits,
challenges, responses, unresolved disagreement, decision, and reason to recheck.
It does not change the underlying CPP or AIREP records.

## Ownership boundaries

| Project | Owns | Does not own |
|---|---|---|
| Measurement Axioms | Measurement and verdict discipline | OAAC workflow, agent execution, certification |
| Claim Preservation Profile | Claim model, transformation rules, conformance, validator, source capsules, source adapters, mapping loss | Organizational decision, contestation governance, runtime execution |
| AIREP | Experimental runtime decision/control/execution/effect records | Evaluation quality, semantic truth, OAAC decision |
| OAAC | Question workflow, review/contestation history, revision-aware recheck, local workbench, scenario commons, stewardship | A second claim model, a second CPP validator, universal safety verdict |
| External runners | Evaluation execution and their native records | OAAC governance or endorsement |

There is exactly one maintained Phionyx claim repository:
`claim-preservation-profile`. A user may use CPP without OAAC, OAAC without
AIREP, or an external runner without any private Phionyx system.

## OAAC-owned records

OAAC should eventually define two narrow workflow contracts. Neither replaces a
claim schema.

### Assurance question

- the user's practical question and decision context;
- required observations and explicit non-claims;
- the subject and revision-selection policy;
- references to scenarios or runner configuration; and
- recheck triggers.

The question contract identifies what the user needs. A resulting evaluation
claim remains a CPP record.

### Review case

- immutable references to CPP and optional AIREP records;
- participant identity or declared anonymity mode;
- challenges to source, observer, mapping, scope, revision, or interpretation;
- responses and unresolved disagreements;
- the user's decision and qualifications; and
- recheck requests and successor case links.

The review case records deliberation. It cannot rewrite evidence or declare its
own challenge resolved without a recorded response and decision.

## Local-first workbench

The intended workbench is a client of public contracts. It should:

1. run without a mandatory hosted account;
2. keep private evidence local unless the user exports it;
3. show concise and technical views over the same underlying records;
4. keep `REFUTED`, `NOT_MEASURED`, processing failure, and staleness distinct;
5. allow a user to contest a conclusion without editing historical evidence;
6. compare revisions and request bounded rechecks; and
7. export a portable review case for another implementation.

None of those properties is established by this architecture viewer. They are
implementation and usability gates.

## Public scenario commons

The commons should contain rights-cleared assurance questions, observation
requirements, counterexamples, synthetic fixtures, reproducibility reports, and
recorded disagreements. It should not become a central authority that decides
which AI systems are safe. Multiple tools must be able to run or challenge the
same public scenario.

## Source and commercial boundary

```mermaid
flowchart LR
    PUB["Public OAAC contracts and commons"] -->|documented interface| IMPL["Independent public or private implementation"]
    IMPL -->|scoped records, not source code| REVIEW["OAAC review workflow"]
    PRIV["Private product code, data, and algorithms"] -. no automatic source flow .-> PUB
    CPP["Public CPP records"] --> REVIEW
    AIREP["Optional public AIREP records"] --> REVIEW
```

OAAC does not require private source, training data, customer records, or product
logic. Public contracts can support both noncommercial public-interest tools and
commercial implementations. A transfer from private work requires a separate
ownership, confidentiality, third-party-license, patent, provenance, and exact
release-byte review.

## Evidence ceiling

This architecture establishes project boundaries and a testable implementation
target. It does not establish that the workflow is usable, secure, effective,
independently implemented, deployed, or beneficial in practice.
