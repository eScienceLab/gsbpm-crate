---
# The profile's metadata, from which the Profile Crate is generated
profile:
  name: "Generic Statistical Business Process Model (GSBPM) version 5.2"
  description: "An RO-Crate profile for crates that describe the activities of organisations that collect, manage or distribute data with the phases and sub-processes of the UNECE Generic Statistical Business Process Model (GSBPM) v5.2."
  license: {id: "http://spdx.org/licenses/CC-BY-4.0", name: "Creative Commons Attribution 4.0 International"}
  authors:
    - {name: "TODO: name", id: "https://orcid.org/TODO"}
date: 2026-12-08
version: dev
status: draft
permalink: https://w3id.org/gsbpm-skos/dev
signposting:
  - {rel: describedby, href: profile/ro-crate-metadata.json, type: application/ld+json, profile: 'https://w3id.org/ro/crate'}
  - {rel: cite-as, href: 'https://w3id.org/gsbpm-skos/dev'}
  - {rel: license, href: 'http://spdx.org/licenses/CC-BY-4.0'}
  - {rel: type, href: 'https://schema.org/CreativeWork'}
  - {rel: type, href: 'https://schema.org/AboutPage'}
---

# Generic Statistical Business Process Model (GSBPM) version 5.2

## Overview

The [Generic Statistical Business Process Model](https://unece.github.io/GSBPM-5.2/)
(GSBPM) v5.2, published by the UNECE High-Level Group for the Modernisation of
Official Statistics, describes the phases, sub-processes and overarching
activities of producing official statistics. The CLIMATE-ADAPT4EOSC project
uses it as a common language for the activities of any organisation that
collects, manages or distributes data, without changing the model itself:
its descriptions are enriched with annotations (`skos:editorialNote`) for use
outside the statistical community.

This profile publishes GSBPM v5.2 as a vocabulary, the
[terms](../terms/index.md) `https://w3id.org/gsbpm-skos/terms#<Name>`
(also as SKOS, [terms.ttl](../terms/terms.ttl)), and lets
[RO-Crate 1.3](https://w3id.org/ro/crate/1.3) crates refer to its phases and
sub-processes. It does not prescribe how the terms are used: it says how a
crate claims to use them, and suggests one place to put them, the
`additionalType` of an action.

GSBPM is © UNECE, licensed under
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). If you re-use all
or part of it, please attribute it to the United Nations Economic Commission
for Europe (UNECE), on behalf of the international statistical community.

## Using the profile

A crate that follows this version of the profile lists its IRI, shown at the
top of this page, in the `conformsTo` of its root dataset, and meets the
requirements below. The key words MUST, SHOULD and MAY are to be interpreted
as described in [RFC 2119](https://www.rfc-editor.org/rfc/rfc2119).

## Requirements

Each kind of entity a crate has is described below, with the properties it
MUST, SHOULD or MAY have. The same requirements are available as
machine-readable rules, in the
<a href="profile/ro-crate-metadata.json">Profile Crate</a>
(<a href="profile/rules/">rules</a>,
<a href="profile/ro-crate-preview.html">preview</a>).

<!-- entities -->

## Terms

The profile's own terms are listed on the [terms](../terms/index.md) page;
all other types and properties are from schema.org and the RO-Crate 1.3
context unless stated otherwise.

## Validation

Check a crate against this version with
[rocrate-validator](https://github.com/crs4/rocrate-validator), using the
SHACL shapes in `profile/shacl/`, or with
[masp-validate](https://github.com/crate-works/ro-crate-masp-validator),
using the Profile Crate.

## Examples

- [Minimal](examples/minimal/ro-crate-metadata.json)
  (<a href="examples/minimal/ro-crate-preview.html">preview</a>):
  one action typed with GSBPM sub-process 1.1, *Identify needs*.

## Sources

The Profile Crate includes the sources of the vocabulary:

- <a href="profile/sources/GSBPM%20v5.2%20(CES%20endorsed).pdf">GSBPM v5.2</a>
  (<a href="profile/sources/GSBPM%20v5.2%20(CES%20endorsed).docx">Word</a>),
  as endorsed by the Conference of European Statisticians, from
  [UNECE](https://unece.org/statistics/gsbpm-v5.2); also online as
  [HTML](https://unece.github.io/GSBPM-5.2/).
- <a href="profile/sources/GSBPM%20annotation.docx.md">GSBPM 5.2 annotations</a>,
  a draft for review by Hilde Orten (Sikt) and Arofan Gregory (CODATA): the
  annotated descriptions of the phases and sub-processes, with reviewers'
  comments.
