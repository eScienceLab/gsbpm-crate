---
# The terms crate, ro-crate-metadata.json, is generated from this page by
# scripts/profile_tool.py generate: its name is the heading, its description
# the first paragraph, and each row of a table with the columns
# Term | Kind | Description | Mappings | Status is a term (see "Adding a term"
# in DEVELOPMENT.md).
license: {id: "http://spdx.org/licenses/CC-BY-4.0", name: "Creative Commons Attribution 4.0 International"}
date: 2026-12-08
# prefixes for the Mappings and Status columns, besides schema, rdf, rdfs, owl, skos, dct and prov
prefixes: {}
signposting:
  - {rel: describedby, href: ro-crate-metadata.json, type: application/ld+json, profile: 'https://w3id.org/ro/crate'}
  - {rel: cite-as, href: 'https://w3id.org/gsbpm-skos/terms'}
---

# Generic Statistical Business Process Model (GSBPM) 5.2 terms

The phases, sub-processes and overarching activities of the UNECE Generic Statistical Business Process Model (GSBPM) v5.2, with their official descriptions. Their identifiers do not depend on the profile's version.

Each term is named after the phase, sub-process or activity in CamelCase,
such as `IdentifyNeeds` for sub-process 1.1 *Identify needs*. GSBPM is
© UNECE, licensed under
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/); please attribute
it to the United Nations Economic Commission for Europe (UNECE), on behalf of
the international statistical community.

Each term's IRI is `https://w3id.org/gsbpm-skos/terms#<Name>`, the same
in every version of the profile. A term never changes its meaning; a term
that is no longer used is deprecated, not removed. The terms are also
available as an [RO-Crate](ro-crate-metadata.json).

<!-- Add the profile's own terms to a table like this one, outside this
comment; a page may have several, such as one for classes and one for
properties.

| Term       | Kind     | Description                            | Mappings              | Status                                  |
|------------|----------|----------------------------------------|-----------------------|-----------------------------------------|
| `LabNote`  | class    | A note taken while working in the lab. | close: schema:Article |                                         |
| `hasNote`  | property | A lab note about this sample.          |                       |                                         |
| `OldNote`  | class    | An earlier name for a lab note.        |                       | deprecated in 0.2, replaced by `LabNote` |
-->

The full list of terms, with the annotations for use outside the statistical
community, is generated from the annotation table (work in progress).

## Sub-processes

| Term            | Kind  | Description | Mappings | Status |
|-----------------|-------|-------------|----------|--------|
| `IdentifyNeeds` | value | GSBPM sub-process 1.1, Identify needs: the initial investigation and identification of what statistics are needed and what is needed of the statistics. | | |
