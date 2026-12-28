# EcoLoop Architecture

## Purpose

EcoLoop is intended to support community biodiversity documentation and habitat restoration tracking. The architecture should stay modular so that educational content, observation records, and project tracking can evolve independently.

**Current status:** The repository is being redirected from an unrelated AI prototype. The environmental application described here is a target design, not an already working platform.

## Planned components

1. **Observation records** — structured reports about plants, animals, fungi, and other ecological observations.
2. **Species knowledge** — educational species information with sources, regional context, and identification confidence.
3. **Restoration projects** — goals, activities, monitoring records, and progress summaries.
4. **Community workspace** — groups, roles, consent, and project participation.
5. **Data export and integrations** — documented formats and carefully reviewed connections to public biodiversity datasets.

## Core data concepts

### Observation
- Observation identifier
- Observed date
- Taxon name or unknown classification
- Common name and scientific name, when known
- Identification status: unknown, tentative, or verified
- Generalized location
- Observer notes and optional media reference
- Source and review history

### Restoration project
- Project identifier and title
- Responsible group and contact method
- Site description with location precision appropriate to the context
- Target habitat and locally appropriate goals
- Activities and dates
- Monitoring records and outcome notes

## Data quality

An observation is evidence reported by a person; it is not automatically a scientific confirmation. Keep the original report, preserve corrections, record who reviewed an identification, and show uncertainty clearly.

Restoration reporting should distinguish activities (for example, seedlings planted) from outcomes (for example, survival, regeneration, or habitat condition). Avoid claiming ecological recovery from activity counts alone.

## Privacy and ecological safeguards

- Generalize or withhold locations for threatened, rare, or disturbance-sensitive species.
- Obtain consent before collecting personal information or images of people.
- Do not expose private land or community-managed site details without permission.
- Use role-based access for sensitive project records.
- Follow local guidance before recommending planting, collecting, or moving organisms.
- Prefer locally native species and expert-reviewed restoration advice.

## Suggested implementation order

Start with a small, well-tested observation schema and CSV export. Add restoration project tracking only after the data and consent model is clear. A map, species identification automation, or public API should come later, with safeguards designed first.
