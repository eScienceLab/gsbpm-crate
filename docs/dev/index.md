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

TODO: what this profile is for: which RO-Crates follow it, who makes them,
who uses them, and what it adds to [RO-Crate 1.3](https://w3id.org/ro/crate/1.3).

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

- [Hello world](examples/hello-world/ro-crate-metadata.json)
  (<a href="examples/hello-world/ro-crate-preview.html">preview</a>):
  the smallest crate that follows the profile.
