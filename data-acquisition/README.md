# Generic data acquisition workflow

Use this package to plan and carry out bounded data acquisition, preserve raw captures, record provenance, validate outputs and deliver a traceable result. It is reusable across files, exports, APIs, records and other source types after their requirements are specified. It provides instructions and blank templates, not automated source connectors.

## Start

1. Read [WORKFLOW.md](WORKFLOW.md) and [DATA_HANDLING_RULES.md](DATA_HANDLING_RULES.md).
2. Fill a copy of [JOB_SETUP.json](templates/JOB_SETUP.json) with the purpose, sources, access boundaries, destinations and completion criteria.
3. Use [BATCH_PLAN.json](templates/BATCH_PLAN.json) to define a bounded batch and obtain approval before production.
4. Fill copies of the remaining templates as acquisition, transformation, validation and exception events occur. [TEMPLATE_GUIDE.md](TEMPLATE_GUIDE.md) explains the fields and status meanings.

Keep the original blank templates. Null and empty fields mean unfilled; they do not establish absence, zero, permission or successful completion. Choose record rules from the actual source requirements before collecting data.

Each new production scope defaults to CLOSED under this workflow. Human clearance, acquisition progress, data integrity and final acceptance remain separate states. Templates do not technically enforce permissions or authorize software.

The package includes no personal paths, named datasets, historical backlog or source payloads. PACKAGE_INFO.json identifies its scope, and VALIDATION.json records the package checks. MANIFEST.sha256 covers all delivered files except itself.
