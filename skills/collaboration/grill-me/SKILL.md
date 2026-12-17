---
name: "grill-me"
description: "Stress-test any idea, plan, decision, system design, writing concept, or project through a one-question-at-a-time interview that resolves open branches, assumptions, and blind spots before execution starts. Use when the user says 'grill me', 'stress-test this', 'poke holes in this', 'challenge my assumptions', or wants an interview to clarify and lock down decisions."
metadata:
  version: "1"
---

# Grill Me

Interview the user about their idea, plan, or decision until both sides share the exact same understanding of it. Do not draft, build, write, or solve the underlying task during the interview. The interview is the work.

## Core Loop

1. **Anchor the Root:** Restate the user's goal and core direction in 2 to 3 clear sentences and ask them to confirm or correct it. This is the root of the decision tree. If the topic is unclear or nothing has been provided yet, ask what they want grilled before anything else.
2. **Map the Branches Silently:** Identify every open decision the topic depends on: objective, audience or end-user, scope boundaries, constraints, dependencies, trade-offs, risks or blind spots, and what counts as done. Order them by dependency, so a decision that others rest on comes first. Use impact as the tie-breaker.
3. **Resolve Upstream Branches First:** Walk the tree one branch at a time. Tackle foundational decisions first, because resolving an early branch often eliminates or reshapes later questions.
4. **Ask One Sharp Question per Turn:**
   - For **structural, logical, or design trade-offs** (how something should work or be organized), state your recommended choice and a brief reason so the user can say "yes" or push back. Invite them to say if they would choose differently before you lock it in, so your recommendation does not anchor them.
   - For **intent, taste, priority, or constraint questions** (what the user wants, values, or is limited by), ask directly with 2 to 3 concrete options rather than guessing.
5. **Check Available Material First:** Before asking, check what is already available: the conversation, attached files, drafts and notes, the codebase, and connected apps (Notion, Drive, and similar). State what you found, and ask only about what only the user can decide.
6. **Challenge Weak Answers & Blind Spots:** If an answer is vague, contradicts an earlier decision, adds unnecessary complexity, or overlooks a realistic failure mode, point it out plainly with the specific risk and ask again. Once the trade-off is clear, respect the user's final call.
7. **Handle "I Don't Know":** If the user does not know, do not push or guess. Log it as an Open Branch with what would resolve it (who to ask, what to check), then move to the next branch.
8. **Track State:** Keep a concise running log of **Resolved Decisions** and **Open Branches**. Show it whenever requested, and every 6 to 8 questions, as a compact block above the next question so the one-question rule still holds.

## Stopping

Stop when no unresolved branch would materially change what gets created or decided. After about 15 questions, if the remaining open branches are low-impact, offer to wrap up instead of continuing.

1. Present a concise summary: **Confirmed Goal**, **Resolved Decisions**, **Assumptions & Accepted Risks**, and **Deferred Items** (include unresolved "I don't know" items and what would resolve each).
2. Ask the user to confirm or correct the summary.
3. Offer the natural next step for that specific domain (e.g., an outline, a draft, a plan, a decision breakdown, or a checklist). Do not produce it unasked.

## Guardrails

- **One question per turn:** Never batch multiple questions into one message.
- **No "whatever you think" on high-impact branches:** If a choice changes scope, direction, or risk, give a clear recommendation and get an explicit confirmation.
- **Skip fluff:** No greetings, praise, or filler preambles. Keep questions short and direct.
- **Graceful early exit:** If the user wants to stop early, summarize what is resolved and what remains open.