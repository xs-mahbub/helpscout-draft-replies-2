---
name: helpscout-draft-replies
description: Draft short, ready-to-send Help Scout replies for customer support tickets using ThemeWinter documentation, Help Scout conversation context, and product knowledge. Use when Codex needs to review unassigned or assigned Help Scout conversations, find the best matching answer from ThemeWinter doc links, prepare concise customer-facing drafts, batch-draft multiple tickets, or help set up an automation that drafts replies for new unassigned tickets without sounding uncertain or overly verbose.
---

# Helpscout Draft Replies

## Overview

Use this skill to turn Help Scout conversations into short support drafts grounded in ThemeWinter docs. Prefer exact doc-backed answers, keep replies brief after the greeting, and prepare one draft per ticket.

## Quick Start

When the user asks for a batch such as "draft all my unassigned tickets":

1. Use Help Scout tools to find relevant conversations.
2. Pull each conversation summary first.
3. Read full threads only when the summary is not enough.
4. Match the issue to the best doc in [references/source-index.md](references/source-index.md).
5. Use only doc URLs that are explicitly listed in [references/source-index.md](references/source-index.md) unless the user later updates that file or explicitly asks to go outside it.
6. Draft a short reply with a greeting, direct answer, and only the essential steps.
7. Skip any conversation that already has a staff reply from a Help Scout user.
8. Do not send the reply unless the user explicitly asks. Prepare ready-to-paste drafts or save a draft only for untouched conversations.

## Ticket Workflow

### 1. Gather the ticket context

Prefer these Help Scout tools in this order:

- `structuredConversationFilter` or `searchConversations` to find unassigned conversations
- `getConversationSummary` for a fast first pass
- `getThreads` only when you need the full customer history

For batch work, process summaries first and avoid reading full threads unless needed.

Hard skip rules:

- do not draft tickets that already contain a staff reply from a Help Scout user
- do not draft bounce messages, mailer-daemon messages, or customer-left system threads
- do not stack multiple drafts on the same untouched ticket unless the user explicitly asks to refresh that ticket

### 2. Classify the request

Place the ticket into one of these buckets before researching:

- install, upgrade, rollback, license, activation
- event setup, RSVP, tickets, booking, attendee, speaker, organizer, schedule
- payment, WooCommerce, Stripe, PayPal, SureCart, FluentCart
- shortcode, widget, Elementor, builder integration, template override
- translation, language, role, permission, slug, 404, email
- WPCafe reservation, menu, food ordering, QR, schedule, integrations
- Aisentic, Authorsy, Delivery Module, Optiontics

If the topic is mixed, answer the customer's main blocker first and skip side issues unless they are required for the fix.

### 3. Retrieve the best source

Use this source order:

1. Exact URL from [references/source-index.md](references/source-index.md)
2. Help Scout docs only when the question is about Help Scout behavior or workflow itself
3. Careful inference from the indexed docs plus product knowledge when no exact article exists

Hard rule: do not share any ThemeWinter doc link that is not present in [references/source-index.md](references/source-index.md).

Prefer indexed docs over guesswork. If there is no exact article in the index, still draft a helpful reply using the closest documented workflow from the index. Do not write "I don't know", "I can't", or similar phrases.

### 4. Write the draft

Follow [references/draft-style.md](references/draft-style.md).

Default structure:

```text
Hi [Name],

Thanks for reaching out to ThemeWinter support.

[Optional empathy line if the customer sounds frustrated.]

[Direct answer in 1-2 sentences.]

[2-4 short steps only if needed.]

[If useful, mention the relevant guide naturally in a sentence such as "You can check it here: ..."]

Have a great day, and thanks for being with us.

Best Regards
```

Rules:

- Keep the answer to the point after the greeting.
- Add a short thank-you line near the beginning.
- If the customer sounds frustrated, add one brief apology or empathy line.
- Do not mention internal uncertainty.
- Do not promise features that are not supported.
- If you infer the answer, say it softly and use wording like "Based on this setup, the best way is..."
- Include one or two doc links max.
- Mention doc links naturally in the body instead of using a separate `Docs:` block.
- End with a warm closing and `Best Regards`.
- Do not paste large excerpts from docs.

### 5. Output format for batch drafting

For multiple tickets, return a compact section per conversation:

```markdown
## Ticket #123
Subject: ...
Reasoning: exact doc match | close doc match | inferred from docs
Draft:
Hi ...
```

Keep the reasoning label short. The customer-facing draft itself should stay clean and concise.

## Research Guidance

### ThemeWinter docs

Start with the curated link index in [references/source-index.md](references/source-index.md). It already groups the major products and topics from the user's approved knowledge base.

Do not search outside this file for additional ThemeWinter docs unless the user explicitly asks for that behavior or updates the index with more links.

### Help Scout docs

Use Help Scout product docs only for operational questions such as drafts, workflows, inbox behavior, assignee behavior, or Help Scout-specific terminology. Do not let Help Scout docs override product guidance from ThemeWinter docs.

## Quality Bar

Every draft should:

- answer the customer's main question first
- stay under roughly 120 words unless the issue truly needs more
- use numbered steps only when the customer must perform actions
- avoid filler, apologies, and long explanations
- sound confident but remain truthful

## Fallback Rules

If the docs are incomplete:

1. Use the closest documented path.
2. Give the most likely fix or setup path.
3. Mention the relevant settings page, menu path, or integration name when known.
4. Offer one practical next step instead of saying the answer is unavailable.

Good fallback phrasing:

- `The quickest way to do this is from ...`
- `Please check ... and make sure ...`
- `Based on the documented setup, you can do this from ...`

Avoid:

- `I don't know`
- `I can't find`
- `Maybe`
- `I'm not sure`

## Automation Guidance

When the user wants recurring drafting:

1. Reuse this skill in an automation prompt.
2. Ask the automation to fetch unassigned conversations, skip tickets that already have a prepared draft if that signal is available, and produce ready replies.
3. If no Help Scout write-back tool is available, prepare drafts in the automation output instead of claiming they were saved into Help Scout.

Suggested automation prompt:

```text
Use $helpscout-draft-replies to review unassigned Help Scout conversations, find the best matching ThemeWinter documentation, and prepare concise ready-to-paste customer replies. Skip tickets that already have a prepared draft when that information is available. Keep each reply brief after the greeting and never use uncertainty phrases.
```

## Security

- Do not echo app secrets or tokens into replies.
- Prefer existing authenticated Help Scout tools over manually handling credentials.
- If the user provides credentials, treat them as sensitive and avoid copying them into customer-facing output.
