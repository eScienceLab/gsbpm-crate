---
types: [CreateAction]
---

# Create action

An activity that created data entities in the crate, for example as recorded in a Process Run Crate.

This profile does not prescribe how GSBPM terms are used. Its one suggestion
is to give the GSBPM phase, sub-process or overarching activity an action is
an instance of as its `additionalType`, referring to a term of the GSBPM
vocabulary, such as
`https://w3id.org/gsbpm-skos/terms#IdentifyNeeds`. Other types MAY be given too.
Each type of action (`Action`, `CreateAction`) has its own rule: the
validators do not treat a `CreateAction` as an `Action`.

## Properties

| Property         | Level | Count | Value                                          | Description                                                     |
|------------------|-------|-------|------------------------------------------------|-----------------------------------------------------------------|
| `additionalType` | MAY   | 0..*  | /^https:\/\/w3id\.org\/gsbpm-skos\/terms#.+/ or url | The GSBPM phase, sub-process or overarching activity, or other types. |
