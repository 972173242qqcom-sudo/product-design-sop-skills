---
name: develop-industrial-design-concepts
description: Turn a product brief, user scenario, competitive conclusions, opportunity hypotheses, and design constraints into distinct industrial-design concept directions, visual briefs, and review-ready iteration decisions. Use for concept strategy, AI sketch briefing, concept comparison, and early direction selection; do not use to claim engineering feasibility or final production readiness.
---

# Develop Industrial Design Concepts

Turn research conclusions into a small set of testable product directions before generating or selecting images.

## Establish The Fixed Decision Basis

Before diverging, summarize:

- target user and concrete use scenario;
- the task or behavior the product must change;
- evidence-backed opportunity hypotheses;
- allowed actions and required functions;
- anti-goals, safety boundaries, and known engineering constraints;
- the decision this concept round must support.

Label unsupported assumptions. Do not silently replace evidence-backed constraints because a more visually attractive direction is easier to generate.

## Choose The Mode

- **Direction generation:** create distinct strategy directions before image generation.
- **Visual brief:** translate one approved direction into a controlled AI-sketch brief.
- **Direction review:** compare concepts against the same decision criteria and define the next iteration.

Use only the mode needed for the request. Do not regenerate directions during review unless the current set cannot answer the named decision.

## Generate Distinct Directions

Create two to four directions that differ in user value, intervention mechanism, product relationship, or architecture. Differences in color, styling, CMF, surface language, or minor form variation do not count as separate directions.

For each direction state:

1. core user value;
2. working mechanism;
3. interaction model;
4. physical architecture and key parts;
5. form and CMF intent;
6. what the direction deliberately does not do;
7. biggest assumption or risk;
8. lowest-cost falsification test.

Use the strategy-card structure in `assets/concept-direction-card.md` when a reusable deliverable is needed.

## Translate A Direction Into A Visual Brief

Fix the user task and mechanism, then specify only the variables the image round needs to compare:

- product and core task;
- user and environment;
- component architecture;
- overall proportion;
- visible key structures;
- form language;
- CMF;
- view and representation style.

Add negative constraints derived from the brief and anti-goals. For early rounds, prefer sketches or neutral concept views over advertising renders. Change one major variable per round so improvements remain attributable.

## Review Concepts

Normalize image size, background, view, and information density before comparison. Choose criteria from the decision context; useful defaults include scenario fit, evidence-based differentiation, visible structural credibility, interaction comprehension, visual or brand fit, disturbance level, and validation cost.

Separate:

- visible evidence;
- design assumption;
- engineering unknown;
- decision.

Recommend a primary direction, an optional backup, and stopped directions. Preserve useful mechanisms from rejected concepts when they can be tested independently. End with one explicit question for the next iteration rather than a broad request to “make it better.”

## Boundaries

- Do not infer internal structure, performance, ergonomics, safety, cost, or manufacturability from a concept image alone.
- Do not score unknown evidence as an average value.
- Do not let rendering polish override the product brief.
- Do not copy recognizable brand signatures or protected product identities.
- Treat the output as a concept decision aid, not as engineering validation.

