# TraceMails — AI-Assisted Email Forensics

[Visit TraceMails](https://tracemails.com)

TraceMails is a cybersecurity project focused on email forensic analysis, phishing investigation and AI-assisted threat identification. This repository is the public project overview; application source code is not included.

## Investigation approach

1. Preserve original message and header evidence.
2. Examine sender identity, reply-to, routing and authentication results (SPF, DKIM, DMARC).
3. Extract URLs, domains and attachment metadata without opening suspicious content.
4. Correlate indicators with available intelligence and document uncertainty.
5. Produce an analyst-reviewed assessment and response recommendations.

## Documentation roadmap

- [ ] Sanitized example investigation and sample report
- [ ] High-level architecture and data flow
- [ ] Detection methodology and limitations
- [ ] Evaluation using synthetic or authorized email samples

## Safety and privacy

Do not upload live credentials, private correspondence or confidential client data. AI-assisted classifications require analyst validation.

Maintained by Ratik Raj.

## Reproducible offline demo

[View the implementation and self-tests](demo.py). Requires Python 3.10+; no third-party packages, external services or API keys.

```bash
python demo.py
python demo.py --self-test
```

**Observed result:** The synthetic email produces two review flags: sender/reply-to domain mismatch and a header-reported authentication failure. It also reports one Received hop. This is an educational parser, not the deployed TraceMails application.

**Validation:** 4 automated self-tests passed locally using Python 3.12 with synthetic fixtures. The demo also ran successfully.

**Scope:** AI-assisted educational implementation. Review before operational use; the broader portfolio roadmap remains in progress.
