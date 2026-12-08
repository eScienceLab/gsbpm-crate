---
types: [Dataset]
root: true
---

# Root data entity

The root data entity of an RO-Crate that uses GSBPM 5.2 terms: the dataset
the crate describes.

The crate claims the profile by listing its IRI in `conformsTo`. Other
profiles, such as a [Process Run Crate](https://w3id.org/ro/wfrun/process),
MAY be listed as well.

## Properties

| Property        | Level | Count | Value        | Description                                        |
|-----------------|-------|-------|--------------|----------------------------------------------------|
| `name`          | MUST  | 1     | text         | A short name for the dataset.                      |
| `description`   | MUST  | 1..*  | text         | What the dataset is, for someone who finds it.     |
| `datePublished` | MUST  | 1     | date         | When the crate was published.                      |
| `license`       | MUST  | 1..*  |              | The licence of the dataset, as a URL or an entity. |
| `conformsTo`    | MUST  | 1..*  | this profile | This profile's IRI, among any others.              |
