# Identity pillar self-assessment: Riverbend Federal Services

> FICTIONAL SAMPLE. This report was generated from invented input. It is not an assessment of any real agency, system, or person.

> Reference toolkit. Scores apply the published CISA Zero Trust Maturity Model Version 2.0 Identity descriptions to the answers in the questionnaire. They are not a CISA score, an OMB compliance determination, or a NIST control assessment. A listed NIST SP 800-53 control is related to the function. It is not a baseline selection, a tailoring decision, or evidence that the control is implemented.

Toolkit version 1.0.0. Assessment date 2026-03-18.

## Assessment

- Unit: Office of the Chief Information Officer
- Assessor role: Identity program assessor (fictional)
- Scope: Enterprise workforce identities, contractor and partner identities that use agency applications, and non-person entities used by agency systems. National security systems are out of scope. The public benefits portal is in scope only for the public-authentication question.
- Note: Invented input for the reference toolkit. Any resemblance to a real agency, system, or person is accidental.

## How to read the scores

CISA does not publish a single numeric score for the Identity pillar. This toolkit does not invent one. It scores each Table 2 function on its own. The floor is the lowest function and is the constraint on the pillar, not an official pillar grade. A stage is achieved only when every indicator for that stage and every lower stage is answered yes. Partial does not satisfy an indicator. Indicators are capabilities a higher stage still has. Where a published sentence describes a limitation, such as on-premises stores only, the indicator does not require that limitation to remain. The roadmap moves one stage at a time, in three horizons: Foundation (Traditional or below), Enterprise baseline (Initial, moving toward Advanced), and Continuous identity (Advanced, moving toward Optimal). Inside a horizon, items with more stages left to the stated target come first, then items tied to an open M-22-09 action, then a fixed order that puts authentication, identity stores, and automation ahead of the functions that depend on them. Sequencing notes are toolkit heuristics, not CISA dependencies. The M-22-09 section is a crosswalk. Advanced authentication means phishing-resistant MFA has begun. It is not a coverage attestation.

### Stage meanings used as background

Paraphrase of the stage guiding criteria in CISA ZTMM v2.0, Section 5. The function scores below use Table 2 statements, not these paraphrases.

- **Traditional.** Manual lifecycles and attribute assignment, static policy, pillar-by-pillar enforcement, least privilege set at provisioning, and limited correlation of logs and telemetry.
- **Initial.** Automation of lifecycles and policy has started, some external systems are integrated, least privilege can change after provisioning, and internal visibility is aggregated.
- **Advanced.** Lifecycle and policy controls are automated where they apply, visibility and identity are centralized, enforcement crosses pillars, and least privilege changes with risk and posture.
- **Optimal.** Lifecycles are just-in-time, least privilege is dynamic, monitoring is continuous, and situational awareness is enterprise-wide.

Identity, as CISA uses the word: An identity refers to an attribute or set of attributes that uniquely describes an agency user or entity, including non-person entities.

CISA Zero Trust Maturity Model Version 2.0, Section 5.1 (April 2023).

## Summary

Constraining stage (lowest function): **Traditional**.

Functions: 2 at Traditional; 4 at Initial; 1 at Advanced.

| Function | Kind | Achieved | Target | Toward the next stage |
| --- | --- | --- | --- | --- |
| Authentication | Identity function | Initial | Advanced | 1 of 3 yes, 1 partial |
| Identity Stores | Identity function | Initial | Advanced | 0 of 2 yes, 1 partial |
| Risk Assessments | Identity function | Traditional | Advanced | 0 of 2 yes, 1 partial |
| Access Management | Identity function | Initial | Advanced | 0 of 2 yes, 0 partial |
| Visibility and Analytics | Cross-cutting capability, identity context | Initial | Advanced | 0 of 2 yes, 1 partial |
| Automation and Orchestration | Cross-cutting capability, identity context | Traditional | Advanced | 1 of 3 yes, 1 partial |
| Governance | Cross-cutting capability, identity context | Advanced | Optimal | 0 of 2 yes, 1 partial |

## OMB M-22-09 identity crosswalk

Statuses apply the rules in the toolkit data to this questionnaire. They are not an OMB determination.

| Action | Status | What the answers show |
| --- | --- | --- |
| Centralized identity management | Partial | Identity Stores is Initial. This crosswalk treats Advanced as met and Initial as partial. Automation and orchestration is Traditional. M-22-09 describes centralized identity as the practical way for a large agency to disable departing users promptly. That lifecycle outcome is still open on this questionnaire. |
| MFA at the application layer | Partial | Answer: partial. Question: Is MFA enforced at the application layer, rather than only by authenticating to the network (for example, a VPN) before reaching the application? |
| Phishing-resistant MFA for staff, contractors, and partners | Partial | Authentication is Initial; application-layer MFA is partial. Met requires Advanced authentication and application-layer enforcement. |
| Phishing-resistant option for public users | Not met | Answer: no. Question: Where a public-facing agency system supports MFA, can the public user choose a phishing-resistant authenticator? Answer not_applicable only when no in-scope public system supports MFA. |
| Password composition and rotation | Not met | Answer: no. Question: Have password policies that require special characters, and policies that require regular password rotation, been removed from in-scope systems? |
| Device signal with identity | Partial | Answer: partial. Question: When the agency authorizes a user to a resource, does the decision consider at least one device-level signal together with identity information about the authenticated user? |

### How each action was read

#### Centralized identity management

Agencies must employ centralized identity management systems for agency users that can be integrated into applications and common platforms.

Citation: OMB Memorandum M-22-09, Moving the U.S. Government Toward Zero Trust Cybersecurity Principles, January 26, 2022, Section III.A, Identity, Action 1. https://www.whitehouse.gov/wp-content/uploads/2022/01/m-22-09.pdf

Advanced identity stores are where consolidation and integration begin. Initial, a mix of stores with minimal integration such as single sign-on, is partial. The memo also describes enterprise identity as the practical way to disable departing users promptly. If automation is still below Initial, the report says so beside this action. That note does not by itself change the status.

#### MFA at the application layer

Agencies must use strong MFA throughout their enterprise. MFA must be enforced at the application layer, instead of the network layer.

Citation: OMB M-22-09, Section III.A, Identity, Action 2, first two bullets.

This action is the enforcement point. Whether the factor is phishing-resistant is the next action. A VPN login alone does not meet the memo.

#### Phishing-resistant MFA for staff, contractors, and partners

For agency staff, contractors, and partners, phishing-resistant MFA is required.

Citation: OMB M-22-09, Section III.A, Identity, Action 2. The memo defines phishing-resistant authentication as processes designed to detect and prevent disclosure of authentication secrets and outputs to a website or application masquerading as a legitimate system. It names PIV and WebAuthn, and it says agencies must discontinue SMS, voice, one-time codes, and push for routine self-service access by those users.

Met only when authentication has reached Advanced, the stage at which phishing-resistant MFA for identities has begun, and the application-layer answer is yes. Initial MFA is partial at best: the memo's examples of phishable methods are still allowed by the Initial stage statement. Advanced without application-layer enforcement is partial, because the memo refuses network-only MFA. "Begins to" in Table 2 is not a coverage attestation. Confirm the populations separately.

#### Phishing-resistant option for public users

For public users, phishing-resistant MFA must be an option.

Citation: OMB M-22-09, Section III.A, Identity, Action 2. The memo later says public-facing systems that support MFA must give users the option of phishing-resistant authentication. It points to WebAuthn-based approaches such as security keys.

SP 800-207 says its tenets are not aimed at anonymous public business. M-22-09 still sets this public-MFA requirement, so it is a supplemental question rather than an Identity-pillar stage. Use not_applicable only when no in-scope public system supports MFA.

#### Password composition and rotation

Password policies must not require use of special characters or regular rotation.

Citation: OMB M-22-09, Section III.A, Identity, Action 2, final bullet. The memo says this is consistent with SP 800-63B and directs agencies to remove those policies from all systems. It says removal should not wait on other protections.

IA-5(1) is the related authenticator-management enhancement. The memo, not the enhancement text, is the source of the prohibition. This toolkit does not score SP 800-63B authenticator assurance levels.

#### Device signal with identity

When authorizing users to access resources, agencies must consider at least one device-level signal alongside identity information about the authenticated user.

Citation: OMB M-22-09, Section III.A, Identity, Action 3.

The signal is an authorization input. It depends on the Devices pillar for inventory and posture, which this toolkit does not score. IA-3 is the related identification control and is not a substitute for the signal.

## Gaps to the next stage

### Authentication: Initial to Advanced

- `auth-advanced-all-identities` (no): Has the agency started a defined effort to authenticate all identities with phishing-resistant MFA, even if coverage is not finished?
- `auth-advanced-passwordless` (partial): Is passwordless MFA via FIDO2 or PIV in initial production use for an in-scope population?

### Identity Stores: Initial to Advanced

- `stores-advanced-consolidate` (partial): Has the agency begun securely consolidating self-managed and hosted identity stores, rather than leaving them as permanent parallel silos?
- `stores-advanced-integrate` (no): Does that work integrate identity attributes between some stores, rather than only redirecting sign-on?

### Risk Assessments: Traditional to Initial

- `risk-initial-manual` (partial): Can an analyst review identity risk through a defined manual procedure?
- `risk-initial-static-rules` (no): Do static rules make identity risk visible, for example a defined list of conditions that flag an account?

### Access Management: Initial to Advanced

- `access-advanced-session` (no): Is access, including privileged access, authorized for a need and a session rather than left as a standing grant?
- `access-advanced-tailored` (no): Is that authorization tailored to the actions and the resources involved?

### Visibility and Analytics: Initial to Advanced

- `visibility-advanced-correlation` (partial): Is automated analysis performed across some user and entity activity log types, not only within a single log?
- `visibility-advanced-gap-closure` (no): Has collection been expanded to close identified gaps in identity visibility?

### Automation and Orchestration: Traditional to Initial

- `automation-initial-nonprivileged` (no): Is orchestration of non-privileged users automated?
- `automation-initial-entities` (partial): Is orchestration of self-managed non-person entities automated?

### Governance: Advanced to Optimal

- `governance-optimal-coverage` (no): Do automated enterprise-wide identity policies cover all users and entities across all in-scope systems?
- `governance-optimal-dynamic` (partial): Is enforcement continuous, with policy updates applied dynamically rather than only at the next review cycle?

## Roadmap

Work is sequenced one stage at a time. Open M-22-09 actions are listed in the crosswalk above; items below name an action only when the action's rule is tied to that function.

### 1. Foundation

#### Automation and Orchestration

Traditional → Initial

Current stage: Traditional. Agency manually orchestrates (onboards, offboards, and disables) self-managed identities (users and entities), with little integration, and performs regular review. Next stage on this roadmap: Initial. Agency manually orchestrates privileged and external identities and automates orchestration of non-privileged users and of self-managed entities. The stated target is Advanced (2 stages above the current stage). The roadmap moves one stage at a time.

Still open for the next stage:

- automation-initial-nonprivileged: Is orchestration of non-privileged users automated?
- automation-initial-entities: Is orchestration of self-managed non-person entities automated?

Related controls: AC-2(1), AC-2(3), IA-4(5), AC-2(2). Tenets: 6.

#### Risk Assessments

Traditional → Initial

Current stage: Traditional. Agency makes limited determinations for identity risk (i.e., likelihood that an identity is compromised). Next stage on this roadmap: Initial. Agency determines identity risk using manual methods and static rules to support visibility. The stated target is Advanced (2 stages above the current stage). The roadmap moves one stage at a time.

Still open for the next stage:

- risk-initial-manual: Can an analyst review identity risk through a defined manual procedure?
- risk-initial-static-rules: Do static rules make identity risk visible, for example a defined list of conditions that flag an account?

Related controls: AU-6, IA-10, AC-2(12), AC-2(13). Tenets: 4, 5.

### 2. Enterprise baseline

#### Authentication

Initial → Advanced

Current stage: Initial. Agency authenticates identity using MFA, which may include passwords as one factor and requires validation of multiple entity attributes (e.g., locale or activity). Next stage on this roadmap: Advanced. Agency begins to authenticate all identity using phishing-resistant MFA and attributes, including initial implementation of passwordless MFA via FIDO2 or PIV. The stated target is Advanced (1 stage above the current stage). The roadmap moves one stage at a time.

Still open for the next stage:

- auth-advanced-all-identities: Has the agency started a defined effort to authenticate all identities with phishing-resistant MFA, even if coverage is not finished?
- auth-advanced-passwordless: Is passwordless MFA via FIDO2 or PIV in initial production use for an in-scope population?

Open M-22-09 actions tied to this function: Phishing-resistant MFA for staff, contractors, and partners.

Related controls: IA-2(12), IA-2(6), IA-2(8), IA-5(2). Tenets: 2, 4, 6.

#### Identity Stores

Initial → Advanced

Current stage: Initial. Agency has a combination of self-managed identity stores and hosted identity store(s) (e.g., cloud or other agency) with minimal integration between the store(s) (e.g., Single Sign-on). Next stage on this roadmap: Advanced. Agency begins to securely consolidate and integrate some self-managed and hosted identity stores. The stated target is Advanced (1 stage above the current stage). The roadmap moves one stage at a time.

Still open for the next stage:

- stores-advanced-consolidate: Has the agency begun securely consolidating self-managed and hosted identity stores, rather than leaving them as permanent parallel silos?
- stores-advanced-integrate: Does that work integrate identity attributes between some stores, rather than only redirecting sign-on?

Open M-22-09 actions tied to this function: Centralized identity management.

Related controls: IA-12(6), IA-13, IA-13(2), IA-4(6). Tenets: 1.

#### Access Management

Initial → Advanced

Current stage: Initial. Agency authorizes access, including for privileged access requests, that expires with automated review. Next stage on this roadmap: Advanced. Agency authorizes need-based and session-based access, including for privileged access request, that is tailored to actions and resources. The stated target is Advanced (1 stage above the current stage). The roadmap moves one stage at a time.

Still open for the next stage:

- access-advanced-session: Is access, including privileged access, authorized for a need and a session rather than left as a standing grant?
- access-advanced-tailored: Is that authorization tailored to the actions and the resources involved?

Sequencing notes:

- Authentication is Initial; this sequencing note looks for Advanced. Need-based and session-based access is a weak control if the session was opened with a phishable factor. This crosswalk treats phishing-resistant MFA as Advanced authentication.

Related controls: AC-16, AC-2(11), AC-2(6), AC-24. Tenets: 3, 4, 6.

#### Visibility and Analytics

Initial → Advanced

Current stage: Initial. Agency collects user and entity activity logs and performs routine manual analysis and some automated analysis, with limited correlation between log types. Next stage on this roadmap: Advanced. Agency performs automated analysis across some user and entity activity log types and augments collection to address gaps in visibility. The stated target is Advanced (1 stage above the current stage). The roadmap moves one stage at a time.

Still open for the next stage:

- visibility-advanced-correlation: Is automated analysis performed across some user and entity activity log types, not only within a single log?
- visibility-advanced-gap-closure: Has collection been expanded to close identified gaps in identity visibility?

Related controls: AU-12(1), AU-6(3), AC-2(4), AC-6(9). Tenets: 7.

### 3. Continuous identity

#### Governance

Advanced → Optimal

Current stage: Advanced. Agency implements identity policies for enterprise-wide enforcement with automation and updates policies periodically. Next stage on this roadmap: Optimal. Agency implements and fully automates enterprise-wide identity policies for all users and entities across all systems with continuous enforcement and dynamic updates. The stated target is Optimal (1 stage above the current stage). The roadmap moves one stage at a time.

Still open for the next stage:

- governance-optimal-coverage: Do automated enterprise-wide identity policies cover all users and entities across all in-scope systems?
- governance-optimal-dynamic: Is enforcement continuous, with policy updates applied dynamically rather than only at the next review cycle?

Related controls: AC-1, AC-6, AU-1, IA-1. Tenets: 4, 7.

## Function detail

### Authentication

Identity function. How the agency authenticates users and non-person entities, from static passwords or MFA through phishing-resistant and continuous validation.

Achieved: **Initial**. Target: **Advanced**.

Published statement for the achieved stage:

> Agency authenticates identity using MFA, which may include passwords as one factor and requires validation of multiple entity attributes (e.g., locale or activity).

Reading note: Advanced is the stage at which the agency begins phishing-resistant MFA for identities, including an initial passwordless FIDO2 or PIV implementation. It does not mean every account is already passwordless. Optimal is continuous validation with phishing-resistant MFA, not only at the initial grant. CISA footnote 22 points to FIDO2 and WebAuthn; footnote 23 points to PIV.

Evidence recorded in the questionnaire:

Workforce sign-in to the primary single sign-on broker uses a password plus either a push prompt or a one-time code. Contractor sign-in is refused outside the United States and outside local business hours. Identity-operations administrators use agency PIV in production. There is no funded effort to move the rest of the workforce, contractors, or partners to phishing-resistant MFA. A 40-person FIDO2 security-key pilot is voluntary and is not required for any population. Most business applications are reached only after a VPN login.

| Stage | Indicator | Answer |
| --- | --- | --- |
| Traditional | Are users and non-person entities authenticated with a password, MFA, or both before they access enterprise resources? | yes |
| Traditional | Is that authentication based on the authenticator, rather than on network location alone? | yes |
| Initial | Is MFA required for organizational users who access enterprise resources, even if a password is still one of the factors? | yes |
| Initial | Does authentication validate more than one entity attribute beyond the authenticator itself, such as locale or activity? | yes |
| Advanced | Is phishing-resistant MFA (for example FIDO2/WebAuthn or PIV) in production use for at least one in-scope population, beyond a lab demonstration? | yes |
| Advanced | Has the agency started a defined effort to authenticate all identities with phishing-resistant MFA, even if coverage is not finished? | no |
| Advanced | Is passwordless MFA via FIDO2 or PIV in initial production use for an in-scope population? | partial |
| Optimal | Is identity validated again with phishing-resistant MFA during access, and not only when access is first granted? | no |
| Optimal | Can that later validation restrict or end the session when policy says the initial grant is no longer sufficient? | no |

Related controls:

- **IA-2** Identification and Authentication (Organizational Users). IA-2 requires the organization to uniquely identify and authenticate organizational users. It is the base control for Authentication. Phishing resistance and continuous validation are not part of the base control statement.
- **IA-2(1)** Multi-factor Authentication to Privileged Accounts. IA-2(1) requires multi-factor authentication to privileged accounts. CISA Initial authentication is where MFA becomes the practice. The enhancement does not require the factor to be phishing-resistant.
- **IA-2(2)** Multi-factor Authentication to Non-privileged Accounts. IA-2(2) extends multi-factor authentication to non-privileged accounts. It is the paired enhancement to IA-2(1) for the MFA step in Table 2. It does not require phishing-resistant authenticators.
- **IA-2(6)** Access to Accounts — Separate Device. IA-2(6) requires one authentication factor to come from a device separate from the system being accessed. Separate-device factors are related to phishing-resistant designs. The enhancement is not the M-22-09 definition of phishing resistance.
- **IA-2(8)** Access to Accounts — Replay Resistant. IA-2(8) requires replay-resistant authentication. Replay resistance is one property of stronger authenticators. M-22-09 defines phishing-resistant authentication separately, as resistance to disclosure of secrets to a counterfeit site.
- **IA-2(12)** Acceptance of PIV Credentials. IA-2(12) covers acceptance of PIV credentials. Table 2 names PIV, with FIDO2, in the Advanced authentication statement. Acceptance of PIV is not the same as continuous validation.
- **IA-5** Authenticator Management. IA-5 covers the lifecycle of authenticators. Password, public-key, and federated credentials used by the Authentication function are managed here. The base control does not ban password rotation.
- **IA-5(1)** Password-based Authentication. IA-5(1) is the password-based authenticator enhancement, including composition and change rules the organization defines. M-22-09 tells agencies to remove special-character requirements and regular rotation, and it cites SP 800-63B. IA-5(1) is where that discussion lands. The enhancement text is not a copy of the memo.
- **IA-5(2)** Public Key-based Authentication. IA-5(2) covers public-key authenticators. PIV and WebAuthn-class authenticators named by CISA at Advanced authentication are public-key designs. The enhancement does not name FIDO2.
- **IA-8** Identification and Authentication (Non-organizational Users). IA-8 covers users who are not organizational users under IA-2. M-22-09's phishing-resistant MFA action names partners as well as staff and contractors. Whether a contractor is an organizational user is an agency scoping decision, not something this crosswalk decides.
- **IA-8(1)** Acceptance of PIV Credentials from Other Agencies. IA-8(1) covers accepting another agency's PIV credential. It supports the PIV path named in Advanced authentication when the holder is from outside the agency.
- **IA-8(2)** Acceptance of External Authenticators. IA-8(2) covers acceptance of external authenticators under a defined policy. It is related to partner and public authentication. It does not require those authenticators to be phishing-resistant.
- **IA-11** Re-authentication. IA-11 requires re-authentication under organization-defined circumstances. It is the closest Rev. 5 control to Optimal authentication, which validates identity continuously rather than only at the initial grant. Re-authentication on a schedule is not the same as continuous validation.
- **AC-7** Unsuccessful Logon Attempts. AC-7 limits unsuccessful logon attempts. It hardens the authentication event. It is not multi-factor authentication and it is not phishing resistance.

Related SP 800-207 tenets:

- Tenet 2 (Communication and location): All communication is secured regardless of network location. Tenet 2 says trust is not implied by sitting on an enterprise network, and it calls for source authentication. That is why the Traditional authentication indicator refuses location-only access. The rest of tenet 2 is about protecting the communication itself, which is outside the Identity pillar.
- Tenet 4 (Dynamic policy): Access to resources is determined by dynamic policy—including the observable state of client identity, application/service, and the requesting asset—and may include other behavioral and environmental attributes. Tenet 4 includes the observable state of client identity in the access policy. Attribute checks at Initial authentication, and phishing-resistant identity at Advanced, are identity inputs to that policy.
- Tenet 6 (Dynamic authentication and authorization): All resource authentication and authorization are dynamic and strictly enforced before access is allowed. Tenet 6 is the authentication half of dynamic, enforced access, including MFA and reauthentication. Optimal authentication in Table 2 is the continuous case. Initial MFA is a step toward it, not the tenet completed.

### Identity Stores

Identity function. Where identities live, and how far self-managed and hosted stores are integrated across environments and partners.

Achieved: **Initial**. Target: **Advanced**.

Published statement for the achieved stage:

> Agency has a combination of self-managed identity stores and hosted identity store(s) (e.g., cloud or other agency) with minimal integration between the store(s) (e.g., Single Sign-on).

Reading note: Table 2 describes Traditional as self-managed on-premises stores only. The Traditional indicator asks whether an authoritative store exists, so a later hosted or integrated store still satisfies it. "Only on-premises" is the published picture of that stage, not a limitation higher stages must keep.

Evidence recorded in the questionnaire:

The agency operates an on-premises directory and a hosted cloud identity provider. Single sign-on reaches about half of enterprise applications. The other half keeps local accounts. A consolidation project has a charter and a pilot group, and it does not yet exchange attributes between the two stores. Partner agencies are not connected.

| Stage | Indicator | Answer |
| --- | --- | --- |
| Traditional | Is there an authoritative identity store for agency users and entities, whether the agency operates it or a host does? | yes |
| Initial | Are both self-managed stores and hosted stores (cloud or another agency) in use? | yes |
| Initial | Is there at least minimal integration between those stores, such as single sign-on to some applications? | yes |
| Advanced | Has the agency begun securely consolidating self-managed and hosted identity stores, rather than leaving them as permanent parallel silos? | partial |
| Advanced | Does that work integrate identity attributes between some stores, rather than only redirecting sign-on? | no |
| Optimal | Are the identity stores the agency relies on securely integrated across the partners and environments where integration is appropriate? | no |
| Optimal | Can an application in those environments consume the integrated enterprise identity instead of a local account? | no |

Related controls:

- **IA-2(10)** Single Sign-on. IA-2(10) is the single sign-on enhancement. Table 2 names single sign-on as the example of minimal integration at Initial identity stores.
- **IA-4** Identifier Management. IA-4 covers management of identifiers for individuals, devices, and services. It is the control family home for an identity store. It does not require stores to be consolidated.
- **IA-4(6)** Cross-organization Management. IA-4(6) covers identifier management across organizations. It is related to integrating stores with partners, which Table 2 places at Optimal, with consolidation beginning at Advanced.
- **IA-4(9)** Attribute Maintenance and Protection. IA-4(9) requires attributes of identified individuals, devices, and services to be maintained in protected central storage. Attribute integration is the Advanced identity-store step beyond a sign-on redirect.
- **IA-5(9)** Federated Credential Management. IA-5(9) covers federated credentials. Federation is one way to integrate hosted and partner stores. Federation alone does not meet the Optimal statement that stores are integrated where appropriate.
- **IA-8(4)** Use of Defined Profiles. IA-8(4) requires conformant profiles for identity assertions used across organizational boundaries. It is related to secure integration of hosted and partner identity, not to a local on-premises store alone.
- **IA-12** Identity Proofing. IA-12 requires identity proofing before accounts are issued, resolution to a unique individual, and collection, validation, and verification of evidence. A store is only as sound as the proofing that filled it. The control cites SP 800-63-3 for assurance levels. This toolkit does not score those levels.
- **IA-12(2)** Identity Evidence. IA-12(2) requires evidence of identification at registration. It supports the identity-proofing side of an identity store.
- **IA-12(6)** Accept Externally-proofed Identities. IA-12(6) covers accepting identities proofed elsewhere at a defined assurance level. It is related to partner and cross-agency stores, which Table 2 brings in as integration matures.
- **IA-13** Identity Providers and Authorization Servers. Added in SP 800-53 release 5.1.1 (November 7, 2023). Present in release 5.2.0. Not selected in an SP 800-53B baseline in the 5.1.1 FAQ. Agencies already on Rev. 5 may defer it until release 6.0.0. IA-13 says to employ identity providers and authorization servers to manage user, device, and non-person-entity identities, attributes, and access rights. It is directly related to a consolidated enterprise identity service. It is not a baseline requirement.
- **IA-13(2)** Verification of Identity Assertions and Access Tokens. Enhancement added with IA-13 in release 5.1.1 (November 7, 2023). Same deferral note as IA-13. IA-13(2) requires the source and integrity of identity assertions and access tokens to be verified before access. Integrated stores that issue tokens need that verification. Listing it is not a finding that the enhancement is selected.
- **AC-2** Account Management. AC-2 is account management: creating, enabling, modifying, disabling, and removing accounts. It is the operational control behind an identity store.

Related SP 800-207 tenets:

- Tenet 1 (Resources): All data sources and computing services are considered resources. Services and non-person entities are resources under tenet 1, so the identity store has to be able to represent them, not only people. CISA's identity definition includes non-person entities.

### Risk Assessments

Identity function. How the agency judges the likelihood that an identity is compromised, from limited determinations to real-time continuous analysis.

Achieved: **Traditional**. Target: **Advanced**.

Published statement for the achieved stage:

> Agency makes limited determinations for identity risk (i.e., likelihood that an identity is compromised).

Evidence recorded in the questionnaire:

The service desk sometimes asks a manager whether a reported account looks compromised before resetting it. There is no written procedure for that review and no catalog of static risk rules. Sign-in logs are not used to drive access or response.

| Stage | Indicator | Answer |
| --- | --- | --- |
| Traditional | Does the agency make a determination of identity risk — the likelihood an identity is compromised — before or when it grants access, even if that determination is limited? | yes |
| Initial | Can an analyst review identity risk through a defined manual procedure? | partial |
| Initial | Do static rules make identity risk visible, for example a defined list of conditions that flag an account? | no |
| Advanced | Is some identity-risk analysis automated in production? | no |
| Advanced | Do dynamic rules inform access decisions? | no |
| Advanced | Do dynamic rules inform response activities, such as step-up, restriction, or disablement? | no |
| Optimal | Is identity risk determined in real time from continuous analysis, rather than from a periodic review alone? | no |
| Optimal | Is that real-time determination used to keep protection in place after the initial access decision? | no |

Related controls:

- **IA-10** Adaptive Authentication. IA-10 requires supplemental authentication under defined circumstances, including suspicious behavior. It is related to identity-risk analysis that changes access. Adaptive authentication is not real-time continuous protection by itself.
- **AC-2(12)** Account Monitoring for Atypical Usage. AC-2(12) requires monitoring accounts for atypical usage and reporting it. Atypical-usage monitoring is one input to identity risk. It is not real-time continuous protection by itself.
- **AC-2(13)** Disable Accounts for High-risk Individuals. AC-2(13) requires disabling accounts of individuals who present defined significant risks, within a defined time. It is a response activity of the kind Advanced risk assessment is meant to inform.
- **AU-6** Audit Record Review, Analysis, and Reporting. Identity-risk determinations use the analysis AU-6 describes. Manual review supports Initial risk. Automated analysis supports Advanced and Optimal risk.
- **AU-6(5)** Integrated Analysis of Audit Records. AU-6(5) integrates analysis of audit records with vulnerability and performance information. Combined signals are an input to dynamic identity-risk rules. The enhancement does not require real-time enforcement.

Related SP 800-207 tenets:

- Tenet 4 (Dynamic policy): Access to resources is determined by dynamic policy—including the observable state of client identity, application/service, and the requesting asset—and may include other behavioral and environmental attributes. Tenet 4 allows behavioral and environmental attributes in policy. Identity-risk analysis is how those observations become a decision.
- Tenet 5 (Asset posture): The enterprise monitors and measures the integrity and security posture of all owned and associated assets. Tenet 5 says posture is evaluated when a resource is requested. Identity risk is the subject half of that evaluation. Asset posture itself belongs to the Devices pillar.

### Access Management

Identity function. How access is authorized and how long it lasts, from standing access with periodic review to automated just-in-time and just-enough access.

Achieved: **Initial**. Target: **Advanced**.

Published statement for the achieved stage:

> Agency authorizes access, including for privileged access requests, that expires with automated review.

Reading note: Table 2's Advanced sentence uses the singular "privileged access request." Initial uses the plural "requests." The indicators cover the same idea: privileged access is included, not exempt.

Evidence recorded in the questionnaire:

Standard entitlements and privileged roles are requested through the same workflow. Both expire, and a nightly job removes access that was not renewed. Privileged roles expire every 90 days. Ordinary entitlements expire annually. Access is still a standing grant for the whole period. It is not scoped to a session, an individual action, or a single resource.

| Stage | Indicator | Answer |
| --- | --- | --- |
| Traditional | Is access for both privileged and unprivileged accounts authorized through a defined process? | yes |
| Traditional | Is authorized access reviewed on a periodic cycle? | yes |
| Initial | Does authorized access expire, including access that came from a privileged access request? | yes |
| Initial | Is the review that removes or renews expiring access automated, rather than only a calendar reminder worked by hand? | yes |
| Advanced | Is access, including privileged access, authorized for a need and a session rather than left as a standing grant? | no |
| Advanced | Is that authorization tailored to the actions and the resources involved? | no |
| Optimal | Does automation authorize just-in-time access for the individual action? | no |
| Optimal | Does automation authorize just-enough access for the individual resource the action needs? | no |

Related controls:

- **IA-3** Device Identification and Authentication. IA-3 requires identification and authentication of devices before a connection. It is related to the M-22-09 action that an authorization decision consider a device-level signal with identity. Device identification is not, by itself, that authorization signal, and the Devices pillar owns device posture.
- **AC-2** Account Management. AC-2 also covers the account types and access authorizations that Access Management grants, reviews, and removes.
- **AC-2(6)** Dynamic Privilege Management. AC-2(6) addresses dynamic privilege management. It is related to need-based, session-based, and just-in-time access. Dynamic privilege is not automatically just-enough access.
- **AC-2(7)** Privileged User Accounts. AC-2(7) covers establishment and management of privileged user accounts. Table 2 keeps privileged access inside every Access Management stage rather than treating it as a separate program.
- **AC-2(11)** Usage Conditions. AC-2(11) requires accounts to be used under defined conditions. Conditions on time, action, or resource are part of tailoring access beyond a standing grant.
- **AC-3** Access Enforcement. AC-3 requires approved authorizations to be enforced. Access Management is the identity function that decides those authorizations.
- **AC-3(7)** Role-based Access Control. AC-3(7) is role-based access control. M-22-09 describes RBAC as the common federal pattern of static roles, and says a zero trust architecture should also support finer, dynamic permissions. RBAC remains a real control. It aligns here with standing and expiring access, not with Optimal just-enough access.
- **AC-3(8)** Revocation of Access Authorizations. AC-3(8) requires revocation of access authorizations. Expiring access at Initial, and just-in-time access at Optimal, both depend on revocation actually happening.
- **AC-3(13)** Attribute-based Access Control. AC-3(13) is attribute-based access control. M-22-09 points to ABAC, as described in SP 800-162, for permissions defined by attributes of the subject, object, and environment. It is related to access tailored to actions and resources. Deploying ABAC is not required by the Table 2 sentence.
- **AC-3(14)** Individual Access. AC-3(14) addresses individual access mechanisms. It is related to just-enough access tailored to an individual action and resource, as distinct from access inherited only from a shared role.
- **AC-5** Separation of Duties. AC-5 requires separation of duties for individuals. It constrains how Access Management may combine privileges. It is not a maturity stage.
- **AC-6** Least Privilege. AC-6 is least privilege. CISA's Section 5 guiding criteria move least privilege from provisioning-time (Traditional) to dynamic, just-enough privilege (Optimal). The control is the outcome those stages approach. CISA cites AC-6 in the maturity-model introduction.
- **AC-6(1)** Authorize Access to Security Functions. AC-6(1) requires explicit authorization for access to security functions. It is part of tailoring privileged access to specific actions rather than a standing administrator grant.
- **AC-6(2)** Non-privileged Access for Nonsecurity Functions. AC-6(2) requires non-privileged accounts or roles for nonsecurity functions. It keeps ordinary work off privileged accounts, which every Access Management stage in Table 2 still has to cover.
- **AC-6(5)** Privileged Accounts. AC-6(5) restricts privileged accounts to specific organization-defined roles or personnel. It pairs with AC-2(7) for the privileged half of Access Management.
- **AC-6(7)** Review of User Privileges. AC-6(7) requires review of privileges to validate the need for them. Traditional access uses periodic review. Later stages add expiration and session scope. The enhancement is the review, not just-in-time removal.
- **AC-6(10)** Prohibit Non-privileged Users from Executing Privileged Functions. AC-6(10) prevents non-privileged users from executing privileged functions. It is an enforcement companion to least privilege inside Access Management.
- **AC-16** Security and Privacy Attributes. AC-16 covers associating security and privacy attributes with users, objects, and actions. Attribute-tailored access at Advanced and Optimal depends on those attributes existing and being reliable.
- **AC-24** Access Control Decisions. AC-24 requires organization-defined access control decisions to be applied to each access request before access is enforced. It matches the per-request decision that session-based and just-in-time access need. SP 800-207 describes the same decision at the policy enforcement point.

Related SP 800-207 tenets:

- Tenet 3 (Per-session access): Access to individual enterprise resources is granted on a per-session basis. Tenet 3 is the per-session, least-privilege grant. Table 2 reaches it at Advanced (need-based and session-based) and Optimal (just-in-time and just-enough). A standing periodic review is not per-session access.
- Tenet 4 (Dynamic policy): Access to resources is determined by dynamic policy—including the observable state of client identity, application/service, and the requesting asset—and may include other behavioral and environmental attributes. Tenet 4 is the policy that Access Management enforces. M-22-09's device-level signal sits in the "requesting asset" part of this tenet and is only partly an identity question.
- Tenet 6 (Dynamic authentication and authorization): All resource authentication and authorization are dynamic and strictly enforced before access is allowed. Tenet 6 is also the authorization half: decisions are enforced before access and may be revisited during the transaction.

### Visibility and Analytics

Cross-cutting capability, identity context. Identity-context visibility from CISA ZTMM v2.0 Table 2: activity logs, analysis, and behavior-based situational awareness.

Achieved: **Initial**. Target: **Advanced**.

Published statement for the achieved stage:

> Agency collects user and entity activity logs and performs routine manual analysis and some automated analysis, with limited correlation between log types.

Reading note: These rows are the identity-context visibility capability in Table 2. CISA also publishes enterprise-wide cross-cutting rows in Table 7. This toolkit scores the identity-context rows only.

Evidence recorded in the questionnaire:

Sign-in logs and privileged-administration logs are collected in the agency SIEM. Analysts review a weekly packet by hand, and a small set of alerts fires automatically. Correlation of those two log types exists as a prototype dashboard used by one team. No one has a list of visibility gaps, and collection has not been expanded to close any.

| Stage | Indicator | Answer |
| --- | --- | --- |
| Traditional | Are user and entity activity logs collected? | yes |
| Traditional | Do those logs include activity of privileged credentials? | yes |
| Traditional | Is some routine manual analysis of user or entity activity performed? | yes |
| Initial | Is some automated analysis performed on user or entity activity logs? | yes |
| Initial | Is more than one activity-log type collected so that correlation is possible, even if correlation is still limited? | yes |
| Advanced | Is automated analysis performed across some user and entity activity log types, not only within a single log? | partial |
| Advanced | Has collection been expanded to close identified gaps in identity visibility? | no |
| Optimal | Does identity visibility give the agency situational awareness across the enterprise, rather than a set of disconnected log reviews? | no |
| Optimal | Does automated analysis include behavior-based analytics over user activity? | no |

Related controls:

- **AC-2(4)** Automated Audit Actions. AC-2(4) requires automated audit of account actions. It feeds the activity logs that identity visibility analyzes.
- **AC-6(9)** Log Use of Privileged Functions. AC-6(9) requires logging the use of privileged functions. Table 2's Traditional visibility statement singles out privileged credentials.
- **AU-2** Event Logging. AU-2 requires that the events to be logged are defined and that logging happens. It is the base control for identity visibility.
- **AU-2(4)** Privileged Functions. AU-2(4) includes privileged functions among logged events. It aligns with Table 2's emphasis on privileged-credential activity.
- **AU-3** Content of Audit Records. AU-3 specifies what an audit record contains. Identity analysis cannot correlate what the record does not hold. The control does not require behavior-based analytics.
- **AU-6** Audit Record Review, Analysis, and Reporting. AU-6 requires review, analysis, and reporting of audit records. Table 2 moves that work from routine manual analysis to automated and behavior-based analysis.
- **AU-6(1)** Automated Process Integration. AU-6(1) integrates audit review with automated mechanisms. It is related to the automated analysis that begins at Initial visibility and widens later.
- **AU-6(3)** Correlate Audit Record Repositories. AU-6(3) correlates audit repositories. Table 2's Initial visibility statement still has limited correlation. Advanced is where automated analysis crosses log types. This enhancement is related to that step, not proof that correlation is enterprise-wide.
- **AU-12** Audit Record Generation. AU-12 requires the system to generate the audit records defined for it. Collection in the visibility function depends on generation.
- **AU-12(1)** System-wide and Time-correlated Audit Trail. AU-12(1) calls for a system-wide, time-correlated audit trail. It is related to enterprise situational awareness. A time-correlated trail is not behavior-based analytics.

Related SP 800-207 tenets:

- Tenet 7 (Collected state improves posture): The enterprise collects as much information as possible about the current state of assets, network infrastructure and communications and uses it to improve its security posture. Tenet 7 is collection and use of current-state information. Identity visibility is the identity-pillar share of that collection. The tenet also covers assets and network state, which this pillar does not score.

### Automation and Orchestration

Cross-cutting capability, identity context. Identity lifecycle orchestration from manual joiner-mover-leaver review to behavior-driven automation across environments.

Achieved: **Traditional**. Target: **Advanced**.

Published statement for the achieved stage:

> Agency manually orchestrates (onboards, offboards, and disables) self-managed identities (users and entities), with little integration, and performs regular review.

Reading note: The published Advanced sentence says the agency manually orchestrates privileged user identities and also automates orchestration of all identities with integration across environments. The indicators follow the more specific clause: privileged users may remain on an explicit manual process at Advanced, other populations are automated, and integration spans in-scope environments. Optimal is the stage at which all identities, including privileged users, are automated.

Evidence recorded in the questionnaire:

Joiner, mover, and leaver work for people is a ticket queue with a documented checklist, including privileged and external identities. Self-managed identities are reviewed quarterly. A script disables some service accounts when an owner departs, and it does not cover creation or the rest of the non-person population. Non-privileged user accounts are still opened and closed by hand.

| Stage | Indicator | Answer |
| --- | --- | --- |
| Traditional | Is there a defined process to onboard, offboard, and disable self-managed user and entity identities? | yes |
| Traditional | Are self-managed identities reviewed on a regular cycle? | yes |
| Initial | Is orchestration of non-privileged users automated? | no |
| Initial | Is orchestration of self-managed non-person entities automated? | partial |
| Initial | Is there a defined orchestration process for privileged identities and for external identities, even if that process is still manual? | yes |
| Advanced | Do privileged user identities have an explicit orchestration process that the agency operates, whether that process is still manual or already automated? | no |
| Advanced | Is orchestration automated for identity populations other than privileged users? | no |
| Advanced | Is identity orchestration integrated across all in-scope environments? | no |
| Optimal | Is orchestration automated for all identities, including privileged users? | no |
| Optimal | Is that orchestration fully integrated across environments and driven by behaviors, enrollments, or deployment needs? | no |

Related controls:

- **IA-4(5)** Dynamic Management. IA-4(5) addresses dynamic management of identifiers. It is related to automated orchestration. Dynamic identifier management is not the same as behavior-driven joiner-mover-leaver across every environment.
- **AC-2(1)** Automated System Account Management. AC-2(1) requires automated mechanisms to manage system accounts. Table 2 moves non-privileged and entity orchestration to automation at Initial and widens that automation later.
- **AC-2(2)** Automated Temporary and Emergency Account Management. AC-2(2) automates temporary and emergency accounts, including removal when the window ends. It is related to expiring and just-in-time privileged access, implemented as orchestration.
- **AC-2(3)** Disable Accounts. AC-2(3) requires disabling accounts after a defined period of inactivity and when users leave or change roles. M-22-09 uses prompt disablement of departing employees as a reason to consolidate identity. The enhancement is the disablement outcome, not the architecture.
- **AC-2(8)** Dynamic Account Management. AC-2(8) covers dynamic creation, activation, management, and deactivation of accounts. It is related to Optimal orchestration, which is behavior-, enrollment-, and deployment-driven.

Related SP 800-207 tenets:

- Tenet 6 (Dynamic authentication and authorization): All resource authentication and authorization are dynamic and strictly enforced before access is allowed. SP 800-207 says an enterprise implementing the tenet would be expected to have ICAM in place. Orchestration is how those identity records stay current enough for the decision to be enforced.

### Governance

Cross-cutting capability, identity context. Identity policy coverage and enforcement, from static mechanisms and manual review to continuous, dynamic enterprise-wide policy.

Achieved: **Advanced**. Target: **Optimal**.

Published statement for the achieved stage:

> Agency implements identity policies for enterprise-wide enforcement with automation and updates policies periodically.

Reading note: These rows are the identity-context governance capability in Table 2, not the enterprise-wide governance row in Table 7.

Evidence recorded in the questionnaire:

An enterprise identity policy covers authentication, credentials, access, and lifecycle. A conditional-access baseline enforces it for applications that use the cloud identity provider, and the policy is reviewed every year. Several legacy applications are outside that baseline. Updates are applied on the review cycle, not when conditions change.

| Stage | Indicator | Answer |
| --- | --- | --- |
| Traditional | Are identity policies documented for authentication, credentials, access, and lifecycle? | yes |
| Traditional | Are those policies enforced with technical mechanisms and reviewed by people? | yes |
| Initial | Are enterprise-wide identity policies defined, rather than only system-by-system documents? | yes |
| Initial | Has implementation of those enterprise-wide policies begun? | yes |
| Advanced | Are enterprise-wide identity policies enforced with automation? | yes |
| Advanced | Are identity policies updated on a defined periodic cycle? | yes |
| Optimal | Do automated enterprise-wide identity policies cover all users and entities across all in-scope systems? | no |
| Optimal | Is enforcement continuous, with policy updates applied dynamically rather than only at the next review cycle? | partial |

Related controls:

- **IA-1** Policy and Procedures. IA-1 is the policy-and-procedures control for the identification and authentication family. It is related to identity governance. It does not set a maturity stage.
- **AC-1** Policy and Procedures. AC-1 is the policy-and-procedures control for access control. Identity governance in Table 2 explicitly includes access policy.
- **AC-6** Least Privilege. Least privilege is also an identity policy outcome. Governance is where that policy is written and enforced.
- **AU-1** Policy and Procedures. AU-1 is the policy-and-procedures control for audit and accountability. Identity governance that requires activity logging rests on it.

Related SP 800-207 tenets:

- Tenet 4 (Dynamic policy): Access to resources is determined by dynamic policy—including the observable state of client identity, application/service, and the requesting asset—and may include other behavioral and environmental attributes. The policy in tenet 4 has to be defined and enforced. That is the identity governance function in Table 2.
- Tenet 7 (Collected state improves posture): The enterprise collects as much information as possible about the current state of assets, network infrastructure and communications and uses it to improve its security posture. SP 800-207 says the collected information should improve policy creation and enforcement. Dynamic policy updates at Optimal governance are that use. Collection without a policy change does not finish the tenet.

## Control crosswalk

Identifiers use the unpadded form from the Rev. 5 publication (IA-2). The OSCAL catalog also publishes zero-padded labels (IA-02).

IA-13 and IA-13(2) were added in release 5.1.1 on November 7, 2023, are present in release 5.2.0, and were not selected in an SP 800-53B baseline in the release 5.1.1 FAQ. NIST said agencies already on Rev. 5 may defer that patch until release 6.0.0. Every other identifier in this file appears in the September 2020 publication, which includes updates as of December 10, 2020.

Titles match the OSCAL 5.2.0 title field, except IA-2(6). OSCAL stores that title as "Access to Accounts —separate Device". The Rev. 5 heading is "ACCESS TO ACCOUNTS — SEPARATE DEVICE", and this file uses "Access to Accounts — Separate Device".

| Control | Title | Function | Why it is listed |
| --- | --- | --- | --- |
| IA-1 | Policy and Procedures | Governance | IA-1 is the policy-and-procedures control for the identification and authentication family. It is related to identity governance. It does not set a maturity stage. |
| IA-2 | Identification and Authentication (Organizational Users) | Authentication | IA-2 requires the organization to uniquely identify and authenticate organizational users. It is the base control for Authentication. Phishing resistance and continuous validation are not part of the base control statement. |
| IA-2(1) | Multi-factor Authentication to Privileged Accounts | Authentication | IA-2(1) requires multi-factor authentication to privileged accounts. CISA Initial authentication is where MFA becomes the practice. The enhancement does not require the factor to be phishing-resistant. |
| IA-2(2) | Multi-factor Authentication to Non-privileged Accounts | Authentication | IA-2(2) extends multi-factor authentication to non-privileged accounts. It is the paired enhancement to IA-2(1) for the MFA step in Table 2. It does not require phishing-resistant authenticators. |
| IA-2(6) | Access to Accounts — Separate Device | Authentication | IA-2(6) requires one authentication factor to come from a device separate from the system being accessed. Separate-device factors are related to phishing-resistant designs. The enhancement is not the M-22-09 definition of phishing resistance. |
| IA-2(8) | Access to Accounts — Replay Resistant | Authentication | IA-2(8) requires replay-resistant authentication. Replay resistance is one property of stronger authenticators. M-22-09 defines phishing-resistant authentication separately, as resistance to disclosure of secrets to a counterfeit site. |
| IA-2(10) | Single Sign-on | Identity Stores | IA-2(10) is the single sign-on enhancement. Table 2 names single sign-on as the example of minimal integration at Initial identity stores. |
| IA-2(12) | Acceptance of PIV Credentials | Authentication | IA-2(12) covers acceptance of PIV credentials. Table 2 names PIV, with FIDO2, in the Advanced authentication statement. Acceptance of PIV is not the same as continuous validation. |
| IA-3 | Device Identification and Authentication | Access Management | IA-3 requires identification and authentication of devices before a connection. It is related to the M-22-09 action that an authorization decision consider a device-level signal with identity. Device identification is not, by itself, that authorization signal, and the Devices pillar owns device posture. |
| IA-4 | Identifier Management | Identity Stores | IA-4 covers management of identifiers for individuals, devices, and services. It is the control family home for an identity store. It does not require stores to be consolidated. |
| IA-4(5) | Dynamic Management | Automation and Orchestration | IA-4(5) addresses dynamic management of identifiers. It is related to automated orchestration. Dynamic identifier management is not the same as behavior-driven joiner-mover-leaver across every environment. |
| IA-4(6) | Cross-organization Management | Identity Stores | IA-4(6) covers identifier management across organizations. It is related to integrating stores with partners, which Table 2 places at Optimal, with consolidation beginning at Advanced. |
| IA-4(9) | Attribute Maintenance and Protection | Identity Stores | IA-4(9) requires attributes of identified individuals, devices, and services to be maintained in protected central storage. Attribute integration is the Advanced identity-store step beyond a sign-on redirect. |
| IA-5 | Authenticator Management | Authentication | IA-5 covers the lifecycle of authenticators. Password, public-key, and federated credentials used by the Authentication function are managed here. The base control does not ban password rotation. |
| IA-5(1) | Password-based Authentication | Authentication | IA-5(1) is the password-based authenticator enhancement, including composition and change rules the organization defines. M-22-09 tells agencies to remove special-character requirements and regular rotation, and it cites SP 800-63B. IA-5(1) is where that discussion lands. The enhancement text is not a copy of the memo. |
| IA-5(2) | Public Key-based Authentication | Authentication | IA-5(2) covers public-key authenticators. PIV and WebAuthn-class authenticators named by CISA at Advanced authentication are public-key designs. The enhancement does not name FIDO2. |
| IA-5(9) | Federated Credential Management | Identity Stores | IA-5(9) covers federated credentials. Federation is one way to integrate hosted and partner stores. Federation alone does not meet the Optimal statement that stores are integrated where appropriate. |
| IA-8 | Identification and Authentication (Non-organizational Users) | Authentication | IA-8 covers users who are not organizational users under IA-2. M-22-09's phishing-resistant MFA action names partners as well as staff and contractors. Whether a contractor is an organizational user is an agency scoping decision, not something this crosswalk decides. |
| IA-8(1) | Acceptance of PIV Credentials from Other Agencies | Authentication | IA-8(1) covers accepting another agency's PIV credential. It supports the PIV path named in Advanced authentication when the holder is from outside the agency. |
| IA-8(2) | Acceptance of External Authenticators | Authentication | IA-8(2) covers acceptance of external authenticators under a defined policy. It is related to partner and public authentication. It does not require those authenticators to be phishing-resistant. |
| IA-8(4) | Use of Defined Profiles | Identity Stores | IA-8(4) requires conformant profiles for identity assertions used across organizational boundaries. It is related to secure integration of hosted and partner identity, not to a local on-premises store alone. |
| IA-10 | Adaptive Authentication | Risk Assessments | IA-10 requires supplemental authentication under defined circumstances, including suspicious behavior. It is related to identity-risk analysis that changes access. Adaptive authentication is not real-time continuous protection by itself. |
| IA-11 | Re-authentication | Authentication | IA-11 requires re-authentication under organization-defined circumstances. It is the closest Rev. 5 control to Optimal authentication, which validates identity continuously rather than only at the initial grant. Re-authentication on a schedule is not the same as continuous validation. |
| IA-12 | Identity Proofing | Identity Stores | IA-12 requires identity proofing before accounts are issued, resolution to a unique individual, and collection, validation, and verification of evidence. A store is only as sound as the proofing that filled it. The control cites SP 800-63-3 for assurance levels. This toolkit does not score those levels. |
| IA-12(2) | Identity Evidence | Identity Stores | IA-12(2) requires evidence of identification at registration. It supports the identity-proofing side of an identity store. |
| IA-12(6) | Accept Externally-proofed Identities | Identity Stores | IA-12(6) covers accepting identities proofed elsewhere at a defined assurance level. It is related to partner and cross-agency stores, which Table 2 brings in as integration matures. |
| IA-13 | Identity Providers and Authorization Servers | Identity Stores | IA-13 says to employ identity providers and authorization servers to manage user, device, and non-person-entity identities, attributes, and access rights. It is directly related to a consolidated enterprise identity service. It is not a baseline requirement. |
| IA-13(2) | Verification of Identity Assertions and Access Tokens | Identity Stores | IA-13(2) requires the source and integrity of identity assertions and access tokens to be verified before access. Integrated stores that issue tokens need that verification. Listing it is not a finding that the enhancement is selected. |
| AC-1 | Policy and Procedures | Governance | AC-1 is the policy-and-procedures control for access control. Identity governance in Table 2 explicitly includes access policy. |
| AC-2 | Account Management | Identity Stores | AC-2 is account management: creating, enabling, modifying, disabling, and removing accounts. It is the operational control behind an identity store. |
| AC-2 | Account Management | Access Management | AC-2 also covers the account types and access authorizations that Access Management grants, reviews, and removes. |
| AC-2(1) | Automated System Account Management | Automation and Orchestration | AC-2(1) requires automated mechanisms to manage system accounts. Table 2 moves non-privileged and entity orchestration to automation at Initial and widens that automation later. |
| AC-2(2) | Automated Temporary and Emergency Account Management | Automation and Orchestration | AC-2(2) automates temporary and emergency accounts, including removal when the window ends. It is related to expiring and just-in-time privileged access, implemented as orchestration. |
| AC-2(3) | Disable Accounts | Automation and Orchestration | AC-2(3) requires disabling accounts after a defined period of inactivity and when users leave or change roles. M-22-09 uses prompt disablement of departing employees as a reason to consolidate identity. The enhancement is the disablement outcome, not the architecture. |
| AC-2(4) | Automated Audit Actions | Visibility and Analytics | AC-2(4) requires automated audit of account actions. It feeds the activity logs that identity visibility analyzes. |
| AC-2(6) | Dynamic Privilege Management | Access Management | AC-2(6) addresses dynamic privilege management. It is related to need-based, session-based, and just-in-time access. Dynamic privilege is not automatically just-enough access. |
| AC-2(7) | Privileged User Accounts | Access Management | AC-2(7) covers establishment and management of privileged user accounts. Table 2 keeps privileged access inside every Access Management stage rather than treating it as a separate program. |
| AC-2(8) | Dynamic Account Management | Automation and Orchestration | AC-2(8) covers dynamic creation, activation, management, and deactivation of accounts. It is related to Optimal orchestration, which is behavior-, enrollment-, and deployment-driven. |
| AC-2(11) | Usage Conditions | Access Management | AC-2(11) requires accounts to be used under defined conditions. Conditions on time, action, or resource are part of tailoring access beyond a standing grant. |
| AC-2(12) | Account Monitoring for Atypical Usage | Risk Assessments | AC-2(12) requires monitoring accounts for atypical usage and reporting it. Atypical-usage monitoring is one input to identity risk. It is not real-time continuous protection by itself. |
| AC-2(13) | Disable Accounts for High-risk Individuals | Risk Assessments | AC-2(13) requires disabling accounts of individuals who present defined significant risks, within a defined time. It is a response activity of the kind Advanced risk assessment is meant to inform. |
| AC-3 | Access Enforcement | Access Management | AC-3 requires approved authorizations to be enforced. Access Management is the identity function that decides those authorizations. |
| AC-3(7) | Role-based Access Control | Access Management | AC-3(7) is role-based access control. M-22-09 describes RBAC as the common federal pattern of static roles, and says a zero trust architecture should also support finer, dynamic permissions. RBAC remains a real control. It aligns here with standing and expiring access, not with Optimal just-enough access. |
| AC-3(8) | Revocation of Access Authorizations | Access Management | AC-3(8) requires revocation of access authorizations. Expiring access at Initial, and just-in-time access at Optimal, both depend on revocation actually happening. |
| AC-3(13) | Attribute-based Access Control | Access Management | AC-3(13) is attribute-based access control. M-22-09 points to ABAC, as described in SP 800-162, for permissions defined by attributes of the subject, object, and environment. It is related to access tailored to actions and resources. Deploying ABAC is not required by the Table 2 sentence. |
| AC-3(14) | Individual Access | Access Management | AC-3(14) addresses individual access mechanisms. It is related to just-enough access tailored to an individual action and resource, as distinct from access inherited only from a shared role. |
| AC-5 | Separation of Duties | Access Management | AC-5 requires separation of duties for individuals. It constrains how Access Management may combine privileges. It is not a maturity stage. |
| AC-6 | Least Privilege | Access Management | AC-6 is least privilege. CISA's Section 5 guiding criteria move least privilege from provisioning-time (Traditional) to dynamic, just-enough privilege (Optimal). The control is the outcome those stages approach. CISA cites AC-6 in the maturity-model introduction. |
| AC-6 | Least Privilege | Governance | Least privilege is also an identity policy outcome. Governance is where that policy is written and enforced. |
| AC-6(1) | Authorize Access to Security Functions | Access Management | AC-6(1) requires explicit authorization for access to security functions. It is part of tailoring privileged access to specific actions rather than a standing administrator grant. |
| AC-6(2) | Non-privileged Access for Nonsecurity Functions | Access Management | AC-6(2) requires non-privileged accounts or roles for nonsecurity functions. It keeps ordinary work off privileged accounts, which every Access Management stage in Table 2 still has to cover. |
| AC-6(5) | Privileged Accounts | Access Management | AC-6(5) restricts privileged accounts to specific organization-defined roles or personnel. It pairs with AC-2(7) for the privileged half of Access Management. |
| AC-6(7) | Review of User Privileges | Access Management | AC-6(7) requires review of privileges to validate the need for them. Traditional access uses periodic review. Later stages add expiration and session scope. The enhancement is the review, not just-in-time removal. |
| AC-6(9) | Log Use of Privileged Functions | Visibility and Analytics | AC-6(9) requires logging the use of privileged functions. Table 2's Traditional visibility statement singles out privileged credentials. |
| AC-6(10) | Prohibit Non-privileged Users from Executing Privileged Functions | Access Management | AC-6(10) prevents non-privileged users from executing privileged functions. It is an enforcement companion to least privilege inside Access Management. |
| AC-7 | Unsuccessful Logon Attempts | Authentication | AC-7 limits unsuccessful logon attempts. It hardens the authentication event. It is not multi-factor authentication and it is not phishing resistance. |
| AC-16 | Security and Privacy Attributes | Access Management | AC-16 covers associating security and privacy attributes with users, objects, and actions. Attribute-tailored access at Advanced and Optimal depends on those attributes existing and being reliable. |
| AC-24 | Access Control Decisions | Access Management | AC-24 requires organization-defined access control decisions to be applied to each access request before access is enforced. It matches the per-request decision that session-based and just-in-time access need. SP 800-207 describes the same decision at the policy enforcement point. |
| AU-1 | Policy and Procedures | Governance | AU-1 is the policy-and-procedures control for audit and accountability. Identity governance that requires activity logging rests on it. |
| AU-2 | Event Logging | Visibility and Analytics | AU-2 requires that the events to be logged are defined and that logging happens. It is the base control for identity visibility. |
| AU-2(4) | Privileged Functions | Visibility and Analytics | AU-2(4) includes privileged functions among logged events. It aligns with Table 2's emphasis on privileged-credential activity. |
| AU-3 | Content of Audit Records | Visibility and Analytics | AU-3 specifies what an audit record contains. Identity analysis cannot correlate what the record does not hold. The control does not require behavior-based analytics. |
| AU-6 | Audit Record Review, Analysis, and Reporting | Visibility and Analytics | AU-6 requires review, analysis, and reporting of audit records. Table 2 moves that work from routine manual analysis to automated and behavior-based analysis. |
| AU-6 | Audit Record Review, Analysis, and Reporting | Risk Assessments | Identity-risk determinations use the analysis AU-6 describes. Manual review supports Initial risk. Automated analysis supports Advanced and Optimal risk. |
| AU-6(1) | Automated Process Integration | Visibility and Analytics | AU-6(1) integrates audit review with automated mechanisms. It is related to the automated analysis that begins at Initial visibility and widens later. |
| AU-6(3) | Correlate Audit Record Repositories | Visibility and Analytics | AU-6(3) correlates audit repositories. Table 2's Initial visibility statement still has limited correlation. Advanced is where automated analysis crosses log types. This enhancement is related to that step, not proof that correlation is enterprise-wide. |
| AU-6(5) | Integrated Analysis of Audit Records | Risk Assessments | AU-6(5) integrates analysis of audit records with vulnerability and performance information. Combined signals are an input to dynamic identity-risk rules. The enhancement does not require real-time enforcement. |
| AU-12 | Audit Record Generation | Visibility and Analytics | AU-12 requires the system to generate the audit records defined for it. Collection in the visibility function depends on generation. |
| AU-12(1) | System-wide and Time-correlated Audit Trail | Visibility and Analytics | AU-12(1) calls for a system-wide, time-correlated audit trail. It is related to enterprise situational awareness. A time-correlated trail is not behavior-based analytics. |

## SP 800-207 tenets

### Tenet 1. Resources

All data sources and computing services are considered resources.

Citation: NIST SP 800-207, Zero Trust Architecture, Section 2.1, tenet 1 (August 2020). https://doi.org/10.6028/NIST.SP.800-207

Functions: Identity Stores.

### Tenet 2. Communication and location

All communication is secured regardless of network location.

Citation: NIST SP 800-207, Section 2.1, tenet 2 (August 2020). The tenet adds that network location alone does not imply trust and that communication provides source authentication.

Functions: Authentication.

### Tenet 3. Per-session access

Access to individual enterprise resources is granted on a per-session basis.

Citation: NIST SP 800-207, Section 2.1, tenet 3 (August 2020). The tenet adds least privilege for the task and says access to one resource does not grant access to another.

Functions: Access Management.

### Tenet 4. Dynamic policy

Access to resources is determined by dynamic policy—including the observable state of client identity, application/service, and the requesting asset—and may include other behavioral and environmental attributes.

Citation: NIST SP 800-207, Section 2.1, tenet 4 (August 2020).

Functions: Authentication, Risk Assessments, Access Management, Governance.

### Tenet 5. Asset posture

The enterprise monitors and measures the integrity and security posture of all owned and associated assets.

Citation: NIST SP 800-207, Section 2.1, tenet 5 (August 2020). No asset is inherently trusted.

Functions: Risk Assessments.

### Tenet 6. Dynamic authentication and authorization

All resource authentication and authorization are dynamic and strictly enforced before access is allowed.

Citation: NIST SP 800-207, Section 2.1, tenet 6 (August 2020). The discussion expects ICAM, includes MFA for some or all resources, and describes reauthentication and reauthorization during a transaction.

Functions: Authentication, Access Management, Automation and Orchestration.

### Tenet 7. Collected state improves posture

The enterprise collects as much information as possible about the current state of assets, network infrastructure and communications and uses it to improve its security posture.

Citation: NIST SP 800-207, Section 2.1, tenet 7 (August 2020).

Functions: Visibility and Analytics, Governance.

## Sources

- Cybersecurity and Infrastructure Security Agency, Zero Trust Maturity Model, Version 2.0, April 2023. https://www.cisa.gov/sites/default/files/2023-04/CISA_Zero_Trust_Maturity_Model_Version_2_508c.pdf
- OMB Memorandum M-22-09, January 26, 2022. https://www.whitehouse.gov/wp-content/uploads/2022/01/m-22-09.pdf
- NIST Special Publication 800-53, Revision 5, Security and Privacy Controls for Information Systems and Organizations. https://doi.org/10.6028/NIST.SP.800-53r5
- CSRC publication page: https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final
- OSCAL catalog release 5.2.0: https://github.com/usnistgov/oscal-content/tree/main/nist.gov/SP800-53/rev5
- NIST SP 800-207, Zero Trust Architecture, August 2020. https://doi.org/10.6028/NIST.SP.800-207
- NIST SP 800-63B is cited by M-22-09 for password practice. This toolkit does not score assurance levels from that publication.
- NIST SP 800-162 is cited by M-22-09 for attribute-based access control. This toolkit does not reproduce that publication.

---

FICTIONAL SAMPLE. This report was generated from invented input. It is not an assessment of any real agency, system, or person.

Reference toolkit. Scores apply the published CISA Zero Trust Maturity Model Version 2.0 Identity descriptions to the answers in the questionnaire. They are not a CISA score, an OMB compliance determination, or a NIST control assessment. A listed NIST SP 800-53 control is related to the function. It is not a baseline selection, a tailoring decision, or evidence that the control is implemented.
