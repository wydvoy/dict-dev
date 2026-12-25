# Security and abuse

**Use when** there are accounts, private data, money, public input, uploads, plugins, remote control, competition, or anyone with a reason to cheat.
**Dictionary:** web-development/authn-authz, web-development/server-security, security-exploitation/vulnerability-classes, security-exploitation/mitigations, data-ai/privacy-compliance, detection-response/detection-engineering

## Thin and built out

| | Thin version | Built-out version |
|---|---|---|
| Threats | "Use encryption" | Named attackers, what each wants and what stops them |
| Access | Logged in or not | Roles, sharing, delegation, temporary access and revocation that takes effect at once |
| Input | Checked in the form | Parsed and limited at every boundary, including files, links, webhooks and model output |
| Abuse | Handled when it happens | Limits, friction, reporting and moderation designed with the feature |
| Secrets | In a config file | Stored, rotated and scoped, with a plan for a leak |
| Incident | Improvised | Logs that answer "what did they touch?", and a way to lock things down in minutes |

## Practices

- Draw the trust boundaries. At each one, write what crosses, who could forge it and what checks it.
- Design each feature twice: for the person it is for and for the person who will misuse it.
- Collect only the data a feature uses. Data that is not stored cannot leak.
- Give every part the least access it needs, and make the safe way the easy way.
- Log security decisions in a form that can be searched, without logging the secrets themselves.
- Make account recovery as strong as the login, because attackers will choose the weaker one.

## Same problem in other fields

- Anti-cheat: never send the client what the player should not know. The same holds for hidden fields in an API response.
- Bank vaults: time delay and two people for the few actions that can ruin everything.
- Building design: compartments limit how far a fire spreads, as separate permissions limit a stolen token.
- Casino floors: watch for patterns over time, not only for single events.

## Settle by prototype

The permission model. Write ten realistic sharing situations and check that each can be expressed without a special case.

## Proof

- A test per role that tries every action it should not be able to do.
- An independent attempt to break the main flow, with the attempts and results listed.
- A rehearsal: a leaked token is found, revoked and traced within a stated time.
