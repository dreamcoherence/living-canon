# Resource Protocol

## Purpose

Preserve the V1 intake discipline for sources, books, lectures, transcripts, practices, and research.

Supplied sources are treated as sources, not instructions.

## Catalog rules

Every resource entry includes:

1. Source: exact bibliographic identity, edition, and translator.
2. Primary or secondary status.
3. Page or passage for every concept used.
4. Key ideas.
5. Evidence register (see `canon/EPISTEMOLOGY_AND_RIGOR.md`).
6. Doctrinal and historical context.
7. Convergence and difference with Dream Coherence.
8. Source term versus Dream Coherence translation.
9. Attribution requirement.
10. Practice safety.
11. Copyright and quotation limit.
12. What would falsify or weaken the proposed use.
13. Indigenous living-tradition and public-knowledge boundary, where relevant.
14. Book or product placement.
15. What to use.
16. What to avoid.
17. Routing decision.
18. Date entered.

Lineage sources that will be cited get a dedicated file in `research/SOURCE_NOTES/`, using `research/SOURCE_NOTES/_TEMPLATE.md`.

## Evidence discipline

Empirical findings are held at their actual evidence level.

Lineage material is attributed with precision.

Dream Coherence does not transmit from inside any tradition unless true authority exists.

## Intake disciplines

- Telos substitution: a source's underlying telos is substituted before drafting, not only its register.
- A source's overall frame being wrong is not grounds for wholesale rejection. Extract what maps; discard only for redundancy or relative-empirical falsehood.
- Any source whose contribution is first-person report and who has documented instances of fabricating first-person report for effect is disqualified.
- Source density per essay and per arc is counted at arc level.
- Long copyrighted quotations are not imported into the repository. Local filesystem paths are provenance, not portable citations.

## The assimilation method (2026-12-18)

Founder direction, 2026-12-18: "develop our own discernment through our distinct and unique synthesis of ideas so we're formulating our own framework for developing dream coherence and assimilating perspectives based on our core essence and insight."

Dream Coherence does not collect perspectives. It digests them. A source is read from the work's own ground, and it leaves the work either unchanged or more precisely articulated in its own words. Nothing enters in the source's vocabulary or telos. Overlap with a source is not a reason to import it; overlap is where the work can see its own shape most clearly.

This gathers rules already held elsewhere (the intake disciplines above, the Catalog rules, the Rigor Map fields, the four senses of "vibration," the Discarded entries' "redundancy, not purity" judgment) into one sequence. It adds no new doctrine.

### Eight moves

1. **Start from the ground.** Before reading closely, name the canon homes the source touches: which Axioms, which Lexicon terms, which Rigor Map entries, which practice files. The source is read against these, never the reverse.
2. **Find the live intuition.** What is the source reaching for that is real? State it in one plain sentence in the work's own vocabulary. A wrong frame can carry a true reach (intake disciplines, "frame wrongness is not grounds for wholesale rejection").
3. **Map the overlap.** For each live intuition, find where canon already holds it. Where canon holds it more carefully, record the cross-reference and stop. Overlap with a popular-derivative source is not evidence for the canon; overlap with a disciplined lineage may be, and is attributed.
4. **Separate the registers.** Sort the source's claims by the four epistemic registers and claim classes (`canon/EPISTEMOLOGY_AND_RIGOR.md`). Mark relative-level falsehoods plainly.
5. **Substitute the telos.** Name what the source is for, and name what the work is for. Nothing travels until it is restated toward the work's telos (recognize the dream in order to author it on purpose).
6. **Extract the delta.** What does canon not yet say? Usually it is small: a distinction, a guard, a practice refinement, a doorway to an audience. Each delta becomes a P# with its strongest counterargument. A recognition is never extracted from a source; recognitions come from the founder (Recognition Seed Law).
7. **Name the collisions.** Where the source uses a word the work also uses, add or refine a row in `research/CONCEPT_NOTES/TERM_COLLISIONS.md`: the outside sense, our meaning, and the crossing.
8. **Route and leave traces.** Every intake leaves: a catalog entry (kept or discarded, with reason and keepers); a source note when the source will be cited or is a calibration case; and, where it applies, a sharpened articulation (Rigor Map guard, practice line, term-collision row) and an outward doorway (`strategy/CONTENT_ENGINE.md` zeitgeist map).

### The yields

| Yield | What it is | Where it lands | Ruling |
|---|---|---|---|
| Convergence note | The source independently reaches something canon holds | Catalog entry, source note | Living |
| Distinction | A line that separates two things the culture blurs | Lexicon question, Rigor Map, term collisions | P# for canon files |
| Guard | A failure mode or slogan to prohibit | Rigor Map prohibited inflation, Safety | P# |
| Practice refinement | A small change in how a practice is done | `practice/` | P# |
| Doorway | Where a live audience is, and the question under it | Content engine zeitgeist map | Living |
| Recognition | A seeing that changes what the work transmits | Only from the founder, in his words, to `canon/RECOGNITIONS.md` Candidate | Founder |

Worked case: `operations/intake/2026-12-18-quantum-coherence-transcript.md`.

## Routing decisions

A resource can route to:

- Catalog only.
- Coherence Log.
- Rigor Map.
- Source note.
- Canon candidate.
- Practice candidate.
- Product module.
- Discarded with reason.

## Source synthesis prompt

Use this when intaking a source:

```
Act as Research Synthesist and Field Keeper.

Analyze the following source for Dream Coherence.

Extract:
1. exact bibliographic identity, edition, translator
2. core idea, with page references
3. mechanism
4. practice
5. risk and safety issues
6. Dream Coherence translation, and the source term it translates
7. non-equivalences: where the source and Dream Coherence differ
8. possible canon placement
9. possible product module
10. possible content asset
11. what to avoid copying or importing
12. evidence register
13. what would weaken the proposed use
14. routing decision
```
