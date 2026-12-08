# Generic Statistical Business Process Model (GSBPM) version 5.2

An RO-Crate profile for crates that describe the activities of organisations that collect, manage or distribute data with the phases and sub-processes of the UNECE Generic Statistical Business Process Model (GSBPM) v5.2.

- Home page: <https://w3id.org/gsbpm-skos/>, listing the released versions and the terms (published from `docs/` on
  GitHub Pages)
- Development version: [`docs/dev/`](docs/dev/index.md), with its entity pages in
  [`docs/dev/entities/`](docs/dev/entities/) and the generated
  [Profile Crate](docs/dev/profile/ro-crate-metadata.json)
- Terms: [`docs/terms/`](docs/terms/index.md), with the generated
  [terms crate](docs/terms/ro-crate-metadata.json)
- Authors: TODO: names and ORCIDs

## Using the profile

An RO-Crate follows this profile by listing the IRI of one of its released
versions in the `conformsTo` of its root dataset, and meeting that version's
requirements. Check a crate with the validators described in the
specification.

## Contributing

[DEVELOPMENT.md](DEVELOPMENT.md) explains how to build and check the
profile, work with coding agents, publish it and release a version. Coding
agents start with [AGENTS.md](AGENTS.md).

## Licence

The specification, Profile Crate, terms and examples are licensed under the
[Creative Commons Attribution 4.0 International](LICENSE).

This repository was made from the
[RO-Crate MASP profile template](https://github.com/stain/ro-crate-masp-profile-template)
(CC0 1.0). These files keep the licences of their sources (see
[NOTICE](NOTICE)):

- `scripts/masp_to_shacl.py` and the `ro-crate-*` agent skills in `.agents/skills/`,
  copied from [ro-crate-skills](https://github.com/stain/ro-crate-skills):
  [Apache License 2.0](LICENSES/Apache-2.0.txt).
- `scripts/fix_xlsx_sync.py` and `docs/stylesheets/extra.css`, copied from
  [Five Safes RO-Crate](https://github.com/eScienceLab/Five-Safes-RO-Crate):
  [MIT License](LICENSES/MIT.txt).
