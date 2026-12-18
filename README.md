# Zero Trust Identity Pillar Toolkit

A reference CLI for assessing the **Identity** pillar of the
[CISA Zero Trust Maturity Model Version 2.0](https://www.cisa.gov/sites/default/files/2023-04/CISA_Zero_Trust_Maturity_Model_Version_2_508c.pdf)
(April 2023) in a federal-style organization.

It reads a YAML or JSON self-assessment, scores each Identity function at
Traditional, Initial, Advanced, or Optimal, and writes a Markdown and HTML
report. The report lists the gaps to the next stage, a sequenced roadmap, and
crosswalks to NIST SP 800-53 Rev. 5, the seven tenets in NIST SP 800-207, and
the identity actions in OMB Memorandum M-22-09.

**This is a reference toolkit. It is not an official CISA, NIST, or OMB
assessment method, and it does not determine compliance.** The sample
questionnaire and the sample reports are fictional. They are not an assessment
of any real agency, system, or person.

## What the questionnaire covers

CISA's Identity pillar, Table 2, has four functions and three cross-cutting
capabilities written for identity:

| Id | Name | Kind |
| --- | --- | --- |
| `authentication` | Authentication | Pillar function |
| `identity_stores` | Identity Stores | Pillar function |
| `risk_assessments` | Risk Assessments | Pillar function |
| `access_management` | Access Management | Pillar function |
| `visibility_analytics` | Visibility and Analytics | Cross-cutting, identity context |
| `automation_orchestration` | Automation and Orchestration | Cross-cutting, identity context |
| `governance` | Governance | Cross-cutting, identity context |

Table 7 of the maturity model describes the same three capabilities for the
whole enterprise. This toolkit scores the identity-context rows in Table 2
only. It does not score Devices, Networks, Applications and Workloads, or Data.

CISA defines an identity as "an attribute or set of attributes that uniquely
describes an agency user or entity, including non-person entities" (ZTMM v2.0,
Section 5.1).

## How a run fits together

```mermaid
flowchart TD
  subgraph inputs [Inputs]
    Q[Questionnaire in YAML or JSON]
    C[CISA ZTMM v2.0 Table 2 criteria]
    X[NIST SP 800-53 Rev. 5, SP 800-207, and OMB M-22-09 crosswalks]
  end
  Q --> V[Validate the questionnaire]
  C --> V
  V --> S[Score each function]
  S --> G[Gaps, sequencing notes, and the M-22-09 crosswalk]
  X --> G
  G --> MD[Markdown report]
  G --> HTML[HTML report]
```

The arrows below are a toolkit view of how the functions inform one another.
CISA does not draw this graph. A sequencing note is used only when the
prerequisite function is below the stage the note names.

```mermaid
flowchart LR
  subgraph pillar [Identity functions]
    Stores[Identity stores]
    Auth[Authentication]
    Risk[Risk assessments]
    Access[Access management]
  end
  subgraph cross [Cross-cutting, identity context]
    Auto[Automation and orchestration]
    Vis[Visibility and analytics]
    Gov[Governance]
  end
  Stores --> Auth
  Stores --> Auto
  Stores --> Access
  Auth --> Access
  Vis --> Risk
  Gov --> Auth
  Gov --> Access
```

## Install

Python 3.11 or newer.

```bash
python -m pip install -e ".[dev]"
ztid --version
```

## Usage

Write a blank questionnaire, with every indicator set to `no`:

```bash
ztid init -o assessment.yaml
```

Check a completed file. Unquoted `yes` and `no` are accepted. `partial` must
be written as a word, because it is not a YAML boolean.

```bash
ztid validate examples/riverbend-federal-services.yaml
```

Score it and write both reports. Messages about the files go to stderr, so a
single Markdown report can be piped.

```bash
ztid assess examples/riverbend-federal-services.yaml --format both --output examples/output
ztid assess examples/riverbend-federal-services.yaml > report.md
```

Show the published stage statements, or one crosswalk:

```bash
ztid criteria authentication
ztid mappings --framework nist-800-53 --function authentication
ztid mappings --framework nist-800-207
ztid mappings --framework omb-m-22-09
```

JSON works the same way as YAML. `schema_version` must be `1`.

A function block looks like this:

```yaml
authentication:
  target_stage: advanced
  evidence: "What you observed, in your own words."
  responses:
    auth-initial-mfa: yes
    auth-advanced-all-identities: partial
```

`target_stage` is the stage the assessment is planning toward. It does not
change the score. The score comes from the indicators.

Four supplemental questions capture M-22-09 identity actions that Table 2 does
not state on their own: MFA enforced at the application layer, a
phishing-resistant option on public systems that support MFA, removal of
special-character and regular-rotation password rules, and at least one
device-level signal in the authorization decision. `not_applicable` is allowed
only for the public-MFA question, and only when no in-scope public system
supports MFA.

Set `metadata.fictional` to `true` for exercises and samples. The report
banner changes with that flag. The reference disclaimer is always printed,
including when the flag is `false`.

## How scoring works

CISA does not publish one number for the Identity pillar. This toolkit does
not invent one.

A stage is achieved only when every indicator for that stage, and every
indicator for every lower stage, is answered `yes`. `partial` does not
satisfy an indicator. If Traditional is not fully met, the score is **Below
Traditional**, which is not one of the four CISA stages.

Indicators are written as capabilities a higher stage still has. Where Table 2
describes a limitation, the indicator does not require that limitation to
remain. Two published sentences need that reading:

- Traditional identity stores are "only" self-managed and on-premises. The
  Traditional indicator asks whether an authoritative store exists.
- Advanced automation says privileged user identities are orchestrated
  manually and also says orchestration of all identities is automated. The
  indicators follow the more specific clause: privileged users may remain
  manual at Advanced, and Optimal is where every identity, including
  privileged users, is automated.

The floor reported for the pillar is the lowest function. It is the
constraint, not an official pillar grade.

The M-22-09 section is a crosswalk, not a determination. Phishing-resistant
MFA for staff, contractors, and partners is marked met only when
authentication has reached Advanced (the stage at which CISA says the agency
*begins* phishing-resistant MFA) and the application-layer answer is `yes`.
"Begins" is not a coverage attestation. Confirm populations separately.
Centralized identity is marked met at Advanced identity stores, where
consolidation and integration begin, and partial at Initial, where stores are
mixed and integration is minimal, such as single sign-on.

## How the roadmap is ordered

The roadmap moves one stage at a time, toward the `target_stage` in the file.

1. **Foundation.** The function is Traditional or below.
2. **Enterprise baseline.** The function is Initial. The next step is Advanced,
   which is where this crosswalk places phishing-resistant MFA and
   consolidated identity stores.
3. **Continuous identity.** The function is Advanced and the target is still
   ahead, toward Optimal.

Inside a horizon, a larger gap to the stated target comes first, then a
function tied to an open M-22-09 action, then a fixed order: authentication,
identity stores, automation and orchestration, access management, risk
assessments, visibility and analytics, governance. Sequencing notes are
labeled as toolkit heuristics. They are not CISA dependencies.

A function that has already met its stated target, and is not yet Optimal, is
listed under "Beyond the stated target" and is not placed in the work queue.

## Mappings, and the rule on control identifiers

Control identifiers are limited to the IA, AC, and AU families of
[NIST SP 800-53 Revision 5](https://doi.org/10.6028/NIST.SP.800-53r5).
Titles were checked against the NIST OSCAL catalog, release 5.2.0.
Identifiers use the unpadded publication form (`IA-2`), not the zero-padded
OSCAL label (`IA-02`).

`IA-2(6)` is the one normalized title. The OSCAL title field omits a space
(`Access to Accounts —separate Device`). The Rev. 5 heading is
`ACCESS TO ACCOUNTS — SEPARATE DEVICE`.

`IA-13` and `IA-13(2)` were added in release 5.1.1 on November 7, 2023, and
are present in release 5.2.0. The release 5.1.1 FAQ says they were not
selected in an SP 800-53B baseline and that agencies already on Rev. 5 may
defer them until release 6.0.0. The report says so wherever those two are
listed. Every other identifier in the crosswalk appears in the September 2020
publication, including updates as of December 10, 2020.

A listed control is **related**. The toolkit does not select a baseline,
tailor a control, or claim the control is implemented. It does not score
NIST SP 800-63B assurance levels. M-22-09 cites that publication for password
practice, and cites SP 800-162 for attribute-based access control.

The seven tenets are quoted from NIST SP 800-207, Section 2.1 (August 2020).
Tenet 7 is quoted without the serial comma CISA inserts when it summarizes
the same sentence.

Tests fail if a mapped identifier or title drifts from
`tests/verified_titles.py`.

## Fictional sample

[examples/riverbend-federal-services.yaml](examples/riverbend-federal-services.yaml)
is an invented civilian agency. The generated reports are committed so the
shape of the output is visible without running the tool:

- [Markdown](examples/output/riverbend-federal-services.md)
- [HTML](examples/output/riverbend-federal-services.html)

On that input the floor is Traditional. Automation and risk assessments are
Traditional. Authentication, identity stores, access management, and visibility
are Initial. Governance is Advanced. None of the six M-22-09 identity actions
is met. Phishing-resistant workforce MFA and centralized identity are partial.
The public phishing-resistant option and the password-policy action are not met.

## Develop

```bash
python -m pip install -e ".[dev]"
ruff check src tests
pytest
```

GitHub Actions runs that pair on Python 3.11 and 3.12.

Regenerate the sample reports after a wording change. `pytest` checks them
byte for byte.

```bash
ztid assess examples/riverbend-federal-services.yaml --format both --output examples/output
```

## Sources

- Cybersecurity and Infrastructure Security Agency, *Zero Trust Maturity Model*,
  Version 2.0, April 2023.
  <https://www.cisa.gov/sites/default/files/2023-04/CISA_Zero_Trust_Maturity_Model_Version_2_508c.pdf>
- Office of Management and Budget, Memorandum M-22-09, *Moving the U.S.
  Government Toward Zero Trust Cybersecurity Principles*, January 26, 2022.
  <https://www.whitehouse.gov/wp-content/uploads/2022/01/m-22-09.pdf>
- NIST Special Publication 800-53, Revision 5, *Security and Privacy Controls
  for Information Systems and Organizations*, September 2020, with updates as
  of December 10, 2020, and later catalog releases through 5.2.0.
  <https://doi.org/10.6028/NIST.SP.800-53r5>,
  <https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final>
- NIST OSCAL catalog for SP 800-53 Rev. 5, release 5.2.0.
  <https://github.com/usnistgov/oscal-content/tree/main/nist.gov/SP800-53/rev5>
- NIST Special Publication 800-207, *Zero Trust Architecture*, August 2020.
  <https://doi.org/10.6028/NIST.SP.800-207>

Stage statements in the tool are transcriptions of ZTMM v2.0 Table 2, with
line-break hyphens rejoined. They were cross-read against the CISA PDF text
and against later public transcriptions of the same table. Guiding stage
descriptions in the report are labeled paraphrases of Section 5. Indicator
prompts, roadmap horizons, and crosswalk rationales are this toolkit's text.

## License

[MIT](LICENSE).
