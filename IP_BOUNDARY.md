# Public/private source and license boundary

OAAC is designed so an open assurance commons and independently developed
products can coexist without sharing a codebase. This is an operational source
policy, not legal advice.

## What this repository licenses

The files in this repository are released under Apache-2.0. Linked repositories,
documents, tools, and standards keep their own licenses and notices. A registry
link records a relationship; it does not copy, combine, relicense, endorse, or
incorporate the linked work.

## Allowed boundary

- A public or private implementation may implement OAAC contracts under the
  licenses that apply to those contracts.
- An implementation may provide scoped records to an OAAC review path without
  providing its source code, private data, model weights, policies, prompts,
  internal algorithms, or customer material.
- OAAC may consume a documented export or API. The exporter remains a separate
  work unless an explicit integration says otherwise.
- Public findings can identify an interface defect or missing observation. They
  do not grant access to the implementation that produced the record.

## Prohibited automatic flow

- No private repository, source tree, submodule, symlink, build artefact, prompt
  history, local path, internal report, customer record, or confidential example
  is imported into OAAC by default.
- No public contribution may contain material whose owner, license, provenance,
  or right to publish is unknown.
- Optional copyleft components are not vendored or imported into this
  Apache-2.0 package. Their use requires a separate license and architecture
  review.
- A public interface does not make a private implementation OAAC-conformant,
  certified, endorsed, or part of this repository.

## Moving private work into public OAAC

A proposed transfer is a new publication decision. Before any bytes move, the
maintainer records:

1. the exact source and author or rights holder;
2. the intended public files and license;
3. third-party code, data, model, media, and notice obligations;
4. confidentiality and personal-data review;
5. patent and trademark implications;
6. an isolated public staging set with exact path, size, and digest review.

Failure of any check keeps the material outside OAAC. Public summaries should
describe only the interface or measured result that can be supported without
disclosing the private implementation.

## Contributions

Contributions intended for inclusion use the repository's Apache-2.0 terms.
Contributors must have the right to provide the material on those terms and must
identify reused public sources. Discussion, issue reports, and links do not by
themselves transfer ownership or incorporate linked code.
