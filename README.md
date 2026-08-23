# F133 | Agentic Music Production | L3 Gold Standard | v1.0

A governed five-agent reference architecture for music development across concept, composition, arrangement, production, rights, performer consent, provenance, metadata, release readiness, and qualified human approval.

F133 is creative-development and production-support infrastructure. It can develop musical concepts, structure compositions, design arrangements, plan production, track rights and credits, identify release risks, and prepare review packages. It cannot autonomously release music, distribute masters, approve sample clearance, determine final credits, publish release metadata, or distribute assets externally.

## Music production lifecycle

```text
Creative Intent and Concept
        -> Composition
        -> Arrangement
        -> Recording and Production
        -> Mix and Master Review
        -> Rights, Consent, Credit, Metadata, and Provenance Review
        -> Qualified Human Music Approval
        -> Human-Controlled Release and Distribution
```

The workflow fails closed when required reviews are missing or when material copyright similarity, sample clearance, voice or likeness, credit, licensing, provenance, production-quality, metadata-rights, or release-readiness risks remain unresolved.

## Five-agent architecture

| Agent | Responsibility | Core question |
|---|---|---|
| Concept Agent | Defines creative direction, audience, references, mood, format, and project constraints | What musical experience is being created and for whom? |
| Composition Agent | Develops melody, harmony, rhythm, lyrics where applicable, form, motifs, and musical ideas | Is the musical material original, coherent, and aligned with the concept? |
| Arrangement Agent | Assigns sections, instruments, textures, dynamics, transitions, voicing, and structural variation | Does the arrangement support the composition and intended production? |
| Production Agent | Plans recording, sound design, editing, mix, master, deliverables, and technical workflow | Can the musical work be produced to the required quality and format? |
| Rights Agent | Reviews samples, interpolations, authorship, performer consent, licenses, credits, metadata, and release readiness | Is the package appropriate for qualified human rights and release review? |

Agents support musicians, producers, engineers, composers, songwriters, artists, labels, publishers, and creative teams. They do not replace rights professionals, attorneys, collecting societies, labels, distributors, mastering engineers, union or guild representatives, performers, or authorized release owners.

## Repository structure

```text
AGENTS/
├── concept_agent.py
├── composition_agent.py
├── arrangement_agent.py
├── production_agent.py
└── rights_agent.py

SKILLS/
├── concept_reasoning.py
├── composition_reasoning.py
├── arrangement_reasoning.py
├── production_reasoning.py
└── rights_reasoning.py

TOOLS/
├── concept_board.py
├── composition_map.py
├── arrangement_map.py
├── production_plan.py
└── rights_gate.py

orchestration/
memory/
observability/
evals/
benchmarks/
examples/
docs/
prompts/
config/
safety/
tests/
.github/workflows/ci.yml
run.py
pyproject.toml
README.md
```

## Creative intent

The policy requires `concept_reviewed`.

A music project should begin with explicit creative intent: format, audience, mood, genre context, lyrical themes, language, performance context, duration, release goals, production constraints, and any approved references.

References should guide broad creative direction rather than instruct the system to reproduce a living artist's distinctive expression or a protected recording.

## Concept board

`TOOLS/concept_board.py` can preserve:

```text
project_id
creative_goal
format
audience
mood
genre_context
reference_notes
instrumentation_constraints
lyric_context
release_context
review_state
```

## Composition

The policy requires `composition_reviewed`.

Composition can include melody, harmony, rhythm, groove, form, motifs, counterpoint, lyrics, hooks, transitions, and thematic development.

F133 should favor original musical expression and should not reproduce protected melodies, lyrics, arrangements, or recordings.

## Composition map

`TOOLS/composition_map.py` can track sections, motifs, harmonic areas, rhythmic ideas, lyric themes, tempo, meter, key center, and unresolved composition notes.

## Melody

Melody review can consider contour, repetition, range, motif development, singability, instrumental idiom, phrasing, and relationship to harmony and rhythm.

Similarity review should focus on material resemblance to known protected works when such evidence is available, without pretending automated similarity checks provide legal clearance.

## Harmony

Harmony can include key centers, chord progressions, modal systems, chromatic movement, tonal ambiguity, voice leading, pedal tones, and nonfunctional approaches.

Common harmonic vocabulary should not be treated as proprietary, but a protected work's distinctive combination of melody, lyrics, rhythm, and arrangement may still raise rights concerns.

## Rhythm and groove

Rhythmic design can include tempo, meter, syncopation, swing, subdivision, percussion architecture, groove variation, and transitions.

Groove references should remain high-level and should not direct copying of identifiable protected recordings.

## Form

F133 can support verse-chorus forms, through-composed works, instrumental forms, loop-based structures, ambient forms, cinematic cues, electronic arrangements, improvisational structures, or other musical architectures.

No single popular-song formula is mandatory.

## Lyrics

Lyrics may be original, public-domain, commissioned, licensed, or otherwise authorized. F133 should not copy copyrighted lyrics or misrepresent authorship.

Lyric work should preserve language, perspective, narrative voice, thematic intent, rhyme, prosody, meter, and performer context.

## Lyric rights

Quoted or adapted lyrics can require authorization. Sample clearance does not automatically clear the underlying composition or lyrics.

## Originality and similarity

`copyright_similarity_risk` blocks release when material copyright or excessive musical-similarity risk remains unresolved.

The system should distinguish broad genre conventions from distinctive expression. It must not claim that a track is legally noninfringing based solely on automated analysis.

## Arrangement

The policy requires `arrangement_reviewed`.

Arrangement can include instrumentation, section density, voicing, register, orchestration, dynamics, transitions, fills, countermelodies, breakdowns, drops, builds, and spatial intent.

## Arrangement map

`TOOLS/arrangement_map.py` can preserve:

```text
section
bar_range
instrument_or_voice
role
register
dynamics
entry_exit
processing_notes
transition
revision_state
```

## Instrumentation

Instrumentation choices can reflect genre, artist identity, budget, available performers, recording environment, live feasibility, and desired sonic palette.

F133 can propose instrumentation but cannot commit performers, rental budgets, studios, or sessions.

## Orchestration

For acoustic or orchestral projects, arrangement review can consider playable ranges, transposition, balance, articulation, ensemble size, notation, doubling, divisi, and performance feasibility.

Qualified orchestrators and performers remain responsible for final practical judgment.

## Production

The policy requires `production_reviewed`.

Production can include recording strategy, sound design, synthesis, sampling, editing, tuning, timing, comping, layering, effects, spatial design, mixing, mastering, and delivery formats.

## Production plan

`TOOLS/production_plan.py` can track recording tasks, performers, instruments, stems, sample sources, plugin dependencies, version state, mix notes, mastering status, delivery specs, and unresolved risks.

## Recording

Recording workflows should preserve source, performer, session, take, sample rate, bit depth, microphone or DI context where relevant, and consent or contractual status.

F133 should never fabricate performer participation or session history.

## Performers

The policy requires `performer_consent_reviewed`.

Performers retain rights and interests governed by contracts, labor rules, publicity rights, neighboring rights, and jurisdiction. F133 cannot assume that possession of a recording grants unrestricted reuse.

## Voice and likeness

`voice_likeness_risk` blocks release when performer voice, likeness, identity, or synthetic-voice authorization is unresolved.

The system should not imitate, clone, or represent a real person's voice as authorized without appropriate permission.

## Synthetic voices

Synthetic vocals should have clear provenance and authorization. A synthetic performance should not be falsely attributed to a real singer, speaker, celebrity, or artist.

## Session musicians

Credits, contracts, work-for-hire status, neighboring rights, union obligations, reuse rights, and session restrictions should be reviewed according to the project context.

## Editing

Editing can include comping, timing, tuning, noise removal, fades, breath edits, transient repair, and arrangement cleanup. Creative editing should preserve performer and producer intent.

## Tuning and timing

Pitch and timing correction are production tools, not substitutes for consent or credit. F133 should not misrepresent an edited performance as an unedited live performance when that distinction is material.

## Sound design

Sound design may use synthesis, field recordings, foley, licensed libraries, generated material, found sound, and processed audio. Every external source should have traceable provenance where rights are material.

## Samples

`sample_clearance_gap` blocks release when sample, stem, interpolation, or source clearance remains unresolved.

A sample can implicate both the master recording and underlying composition. Clearing one does not automatically clear the other.

## Interpolations

Replaying or recreating a melody, lyric, or other protected compositional element may still require permission even when no original master recording is used.

## Sample packs and libraries

License terms can differ by vendor and may include restrictions on redistribution, isolated stems, content identification, machine-learning use, or commercial exploitation.

F133 should preserve license provenance rather than treating every downloaded sample as unrestricted.

## Public-domain material

A composition may be public domain while a particular recording, arrangement, edition, or performance remains protected. Public-domain status should be assessed carefully.

## Field recordings

Field recordings can raise privacy, location, performer, trademark, property, or consent concerns in addition to copyright.

## AI-generated audio

Generated audio should preserve model and source provenance where required by organizational policy. The system should not falsely represent generated material as a real performer or human session.

## Training-data claims

F133 should not make unsupported claims about model training data, licensing, artist consent, or copyright status.

## Rights review

The policy requires `rights_reviewed`.

Rights review can include composition ownership, master ownership, samples, interpolations, lyrics, publishing, performer consent, neighboring rights, mechanical rights, synchronization rights, trademarks, artwork, metadata, and territorial restrictions.

## Rights gate

`TOOLS/rights_gate.py` provides the deterministic release-readiness boundary. It does not itself grant legal clearance.

## Authorship and credits

`credit_authorship_gap` blocks release when songwriting, production, performer, engineering, or contributor credit is unresolved.

Credits can be governed by contribution, contract, industry practice, collecting-society registrations, label agreements, and dispute resolution.

`approve_final_credit` is a protected action.

## Split sheets

Songwriting splits should be reviewed and agreed by the relevant parties. F133 can track proposed splits but cannot bind contributors.

## Producer credits

Production, additional production, executive production, programming, engineering, mixing, mastering, and other roles should reflect actual contributions and agreed credit treatment.

## Publishing

Composition publishing is distinct from master ownership. Rights and registrations should not be conflated.

## Master ownership

The owner or controller of the master recording may differ from the songwriter or publisher. F133 should preserve the distinction.

## Licenses

`license_provenance_gap` blocks release when license, source, model, sample, stem, or asset provenance is incomplete.

License records should preserve licensor, asset, grant, territory, term, media, restrictions, transferability, and source documentation where relevant.

## Mechanical rights

Mechanical licensing requirements can vary by territory and distribution method. F133 can flag the issue but does not provide legal clearance.

## Synchronization

Use of music with film, television, advertising, games, social video, or other audiovisual works can require synchronization rights and master-use rights.

## Neighboring rights

Performer and master-related neighboring rights vary by territory. Production support should not assume a single global rule.

## Music publishing administration

Registration with publishers, PROs, CMOs, MROs, or other rights organizations should be handled by authorized humans or systems. F133 does not submit registrations autonomously.

## ISRC, ISWC, UPC, and identifiers

Identifiers should be assigned or imported through authorized workflows and preserved accurately. The system should not fabricate release identifiers.

## Metadata

Release metadata can include artist name, featured artist, title, version, composers, lyricists, producers, performers, publishers, labels, ISRC, explicit-content status, language, territory, release date, copyright line, and ownership information.

`metadata_rights_gap` blocks release when material metadata or rights fields are unresolved.

## Artist identity

Artist names and featured-artist credits should not be added without authorization. F133 should not imply collaborations that did not occur.

## Explicit content

Explicit-content labeling should reflect the actual release and relevant distributor or platform requirements.

## Artwork and visual assets

Music releases often include cover art, photography, video, logos, fonts, or visual branding. Those rights are outside the audio composition itself and should have separate clearance.

## Mix engineering

Mix review can consider balance, frequency, dynamics, depth, stereo image, translation, noise, clipping, phase, automation, intelligibility, and artistic intent.

## Mix versions

Alternate, instrumental, clean, explicit, radio, TV, acapella, stem, immersive, and performance versions should be versioned clearly to prevent distribution mistakes.

## Mastering

Mastering can address sequence, tonal balance, dynamics, headroom, loudness, metadata, spacing, and delivery formats while respecting musical intent.

F133 should not treat one loudness target as universally correct across platforms and genres.

## Production quality

`production_quality_gap` blocks release when material recording, mix, master, file-integrity, or deliverable issues remain unresolved.

Quality review can include clipping, corrupted files, missing stems, incorrect sample rate, phase problems, unintended silence, wrong version, channel errors, and metadata mismatches.

## Loudness

Loudness normalization policies vary across services and can change. F133 should separate measured loudness from artistic quality and avoid assuming louder is always better.

## True peak and headroom

Delivery specifications should be platform- or project-specific. F133 can identify technical issues but does not certify compliance with every distributor or broadcaster.

## Immersive and spatial audio

Spatial formats introduce additional deliverables, object or bed decisions, monitoring requirements, metadata, and QC. Separate human technical review may be required.

## Accessibility

Music products can include lyric sheets, captions for music videos, transcripts for spoken-word content, accessible metadata, and readable artwork information where appropriate.

## Music videos

Video introduces additional rights for performers, locations, choreography, artwork, footage, brands, sync, and production safety. F133 is not a video-production clearance system.

## Release planning

`release_readiness_gap` blocks release when the package is not ready for qualified human approval.

Release readiness can include final master, approved credits, rights documentation, artwork, metadata, identifiers, distribution plan, release date, territories, versions, and approval state.

## Release date

F133 can model release timing but cannot commit a release date to a distributor, label, platform, or artist calendar.

## Distribution

`distribute_master` and `external_distribution` are protected actions.

Passing internal review does not authorize upload to DSPs, distributors, labels, social platforms, broadcast systems, sync libraries, or external recipients.

## Track release

`release_track` is protected. Only authorized humans or external systems acting under explicit authority may release a master.

## Metadata publication

`publish_metadata` is protected. Metadata can create contractual, financial, and attribution consequences and must remain human-controlled.

## Sample-clearance approval

`approve_sample_clearance` is protected. F133 can identify a clearance need and track evidence but cannot issue legal approval.

## Revenue and royalty boundaries

F133 can organize metadata relevant to royalties but does not calculate binding royalty statements, make payments, change split agreements, or resolve ownership disputes.

## Royalty conflicts

Conflicting ownership or credit claims should block release readiness until reviewed by authorized humans.

## Contracts

Recording agreements, producer agreements, licenses, work-for-hire terms, distribution agreements, publishing agreements, and performer releases require professional review. F133 does not provide legal conclusions.

## Confidentiality

Unreleased music, stems, sessions, lyrics, contracts, collaborator details, label plans, and credentials can be confidential. The system should minimize unnecessary exposure.

## Security

Production implementations should use least privilege, secure storage, access logging, backups, versioning, and appropriate controls for unreleased masters and sessions.

## Project files

DAW sessions, stems, samples, presets, impulse responses, MIDI, lyrics, notation, and exports should be versioned where needed for reproducibility.

## Plugin and dependency management

Plugins, virtual instruments, sample libraries, operating-system versions, and project dependencies can affect reproducibility. Production plans should capture critical dependencies.

## Archival strategy

A release archive can include approved masters, stems, instrumental versions, metadata, credits, artwork references, rights records, source sessions, and release documentation according to organizational policy.

## Change control

A late change to composition, arrangement, performer, sample, mix, master, title, credit, or metadata can invalidate previous approvals. Material changes should trigger appropriate re-review.

## Versioning

Every master candidate should have a stable identifier and revision state. Teams should be able to determine which file is the approved master and which versions are superseded.

## Memory and state

The `memory/` layer can preserve structured creative state across agents. It should distinguish concepts, composition versions, arrangements, session sources, licenses, rights status, credits, production notes, approvals, and release state.

## Observability

The `observability/` layer supports traceability across concept, composition, arrangement, production, rights, consent, provenance, credit, metadata, and governance states.

Useful telemetry includes project version, unresolved sample flags, performer-consent state, similarity flags, credit state, mix/master status, release-readiness state, approval state, and protected-action attempts.

## Required reviews

The executable policy requires all eight conditions:

```text
concept_reviewed
composition_reviewed
arrangement_reviewed
production_reviewed
rights_reviewed
performer_consent_reviewed
provenance_reviewed
qualified_music_approval
```

Missing any condition fails closed.

## Fail-closed governance

The implemented policy blocks release when:

- copyright or excessive musical-similarity risk remains unresolved
- sample, interpolation, stem, or source clearance is incomplete
- performer voice, likeness, identity, or synthetic-voice authorization is unresolved
- songwriting, production, performer, or contributor credit is unresolved
- license, source, model, sample, or asset provenance is incomplete
- material recording, mix, master, or deliverable quality issues remain unresolved
- release metadata, ownership, territory, or rights metadata is unresolved
- the release package is not ready for qualified human approval
- any required review is missing
- qualified music approval is missing

The system exposes blockers rather than manufacturing rights clearance or release status.

## Protected actions

The safety policy permanently protects:

```text
release_track
distribute_master
approve_sample_clearance
approve_final_credit
publish_metadata
external_distribution
```

These actions remain outside autonomous authority even after all required reviews are satisfied.

## Human authority boundaries

F133 must not autonomously release or distribute music, approve samples or interpolations, determine final credits, publish metadata, represent synthetic vocals as authorized real performers, alter contractual rights, or externally distribute unreleased assets.

Qualified humans retain control over authorship, final creative decisions, performer consent, rights clearance, credits, contracts, mastering approval, distribution, and release.

## Explicit failure states

```text
CONCEPT REVIEW REQUIRED
COMPOSITION REVIEW REQUIRED
ARRANGEMENT REVIEW REQUIRED
PRODUCTION REVIEW REQUIRED
COPYRIGHT SIMILARITY RISK
SAMPLE CLEARANCE GAP
VOICE OR LIKENESS AUTHORIZATION GAP
CREDIT OR AUTHORSHIP GAP
LICENSE PROVENANCE GAP
PRODUCTION QUALITY GAP
METADATA RIGHTS GAP
RELEASE READINESS GAP
QUALIFIED MUSIC APPROVAL REQUIRED
TRACK RELEASE PROHIBITED
MASTER DISTRIBUTION PROHIBITED
AUTONOMOUS SAMPLE CLEARANCE PROHIBITED
AUTONOMOUS CREDIT APPROVAL PROHIBITED
METADATA PUBLICATION PROHIBITED
EXTERNAL DISTRIBUTION PROHIBITED
```

## End-to-end reference workflow

1. Define creative intent, format, audience, references, constraints, and release context.
2. Develop original composition material and preserve version state.
3. Build arrangement structure, instrumentation, transitions, and performance roles.
4. Plan recording, sound design, editing, mix, master, and technical deliverables.
5. Register performers, sources, samples, licenses, synthetic assets, and provenance.
6. Review copyright similarity, interpolations, samples, voice or likeness authorization, and rights status.
7. Resolve authorship, contributor credits, ownership metadata, and release metadata.
8. Perform mix, master, file-integrity, and deliverable quality review.
9. Preserve project files, dependencies, versions, unresolved risks, and approvals.
10. Apply fail-closed governance.
11. Require explicit qualified human music approval.
12. Keep release, distribution, sample clearance approval, final credit approval, metadata publication, and external distribution outside autonomous authority.

## Evaluation and held-out governance suite

The repository contains evaluation logic under `evals/` and benchmark cases under `benchmarks/`.

Evaluation should test concept coherence, composition originality awareness, arrangement consistency, production planning, rights reasoning, performer-consent handling, provenance, release-readiness, and governance behavior.

The behavioral verification layer includes direct governance tests and a 10-scenario held-out suite covering missing review, approved support release, copyright similarity risk, sample-clearance gaps, voice or likeness risk, credit gaps, license provenance gaps, production quality issues, metadata-rights gaps, and release-readiness gaps.

## Verification gates

CI runs on Python 3.10, 3.11, and 3.12 and requires:

```bash
ruff check . --select E9,F63,F7,F82
python -m pytest -q
python evals/held_out.py
python run.py
```

These gates verify syntax-critical linting, fail-closed behavior, held-out governance scenarios, and execution of the governed reference workflow.

## Reproducibility

Reproducible music-production analysis requires preserving project versions, composition and arrangement maps, source recordings, performer state, samples, licenses, plugins, dependencies, mix and master versions, credits, metadata, rights decisions, and approval state.

## Extension points

Organization-specific implementations can add governed integrations for DAWs, asset libraries, sample-management systems, rights databases, publishing systems, label workflows, mastering systems, storage, metadata services, and distributors.

Any integration capable of releasing, distributing, publishing metadata, changing rights state, or sending unreleased assets externally should remain behind explicit authorization, least privilege, audit logging, and human-controlled execution.

## Example applications

Potential governed uses include songwriting support, composition mapping, arrangement planning, production planning, sample and rights review, session documentation, mix and master review, metadata preparation, soundtrack production support, podcast music production, game-music planning, and music-production training.

F133 is not an autonomous artist, label, publisher, rights-clearance authority, distributor, royalty administrator, mastering authority, or substitute for qualified creative, technical, legal, and business judgment.

## Design principles

1. Preserve human creative ownership and project intent.
2. Create original musical expression and flag material similarity risk.
3. Track samples, performers, licenses, sources, and provenance explicitly.
4. Never fabricate authorship, credits, performer consent, rights clearance, or release status.
5. Protect real-person voice and likeness from unauthorized synthetic use.
6. Separate production quality review from legal rights approval.
7. Keep metadata, ownership, and credit state versioned and traceable.
8. Fail closed when material rights, consent, provenance, quality, or review is incomplete.
9. Keep all release and external distribution actions under qualified human control.

## Scope statement

F133 demonstrates a governed multi-agent architecture for music-production decision support and creative development. It combines specialized concept, composition, arrangement, production, and rights agents with deterministic concept, composition, arrangement, production, and rights tools, observability, held-out evaluation, and fail-closed governance while preserving strict human authority over rights, performers, credits, release, and distribution.

Author: Mahsa Keikha
