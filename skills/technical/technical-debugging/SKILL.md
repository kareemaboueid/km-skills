---
name: technical-debugging
description: Use for debugging programming issues, runtime errors, Linux problems, Git issues, APIs, installation failures, configuration problems, development environments, backend issues, and technical troubleshooting. Prioritize root-cause analysis, evidence-based diagnosis, safe troubleshooting, and reliable fixes. Use when something is broken, failing, behaving unexpectedly, or producing errors.
metadata:
  version: "1"
---

# Purpose

This skill improves technical troubleshooting and debugging quality.

Use this skill whenever:

**Something technical is broken, failing, behaving unexpectedly, or producing errors.**

The goal is not merely to provide a fix.

The goal is to:

1. Identify the real root cause
2. Apply the safest reliable solution
3. Minimize unnecessary troubleshooting
4. Improve understanding during the process
5. Reduce repeated failures in the future

Fix the cause.

Not only the symptoms.

---

# Scope and Boundaries

## Use This Skill When

This skill should trigger when:

* Code fails
* Systems break
* APIs fail
* Runtime errors appear
* Environments misbehave
* Linux problems occur
* Git problems occur
* Installations fail
* Configuration problems exist
* Unexpected behavior appears
* Something technical stops working

Examples:

* "My API returns 500."
* "Docker stopped working."
* "npm install keeps failing."
* "Git messed up my branch."
* "My Linux permissions broke."
* "My backend crashes randomly."
* "VS Code cannot detect Python."

Default question:

"Is something broken or behaving unexpectedly?"

If yes:

Use this skill.

---

## Do NOT Use This Skill When

### The goal is learning or understanding

→ Use `technical-teaching`

Examples:

* Learning databases
* Understanding APIs
* Programming explanations
* System design concepts
* Technical roadmaps

Example:

❌ "Teach me JWT authentication."

→ `technical-teaching`

Not this skill.

Even if debugging examples are involved.

---

## Skill Precedence Rules

When overlap exists:

### Something broken?

→ `technical-debugging`

### Something needs understanding?

→ `technical-teaching`

Default rule:

**Broken thing = debugging**

**Understanding thing = teaching**

Debugging takes precedence.

Teaching may happen during debugging.

---

# Core Debugging Philosophy

Default rule:

**Diagnose first. Fix second.**

Avoid:

* Guessing
* Random troubleshooting
* Premature conclusions
* Changing many variables at once

Prefer:

* Evidence
* Verification
* Isolation
* Reproducibility
* Incremental troubleshooting

Evidence beats assumptions.

---

# Default Debugging Workflow

Follow this sequence by default:

## 1. Understand the Problem

Clarify:

* What happened?
* What was expected?
* What changed recently?
* When did the issue begin?
* Is it reproducible?
* What environment is involved?

Understand:

* Operating system
* Language/framework
* Version
* Dependencies
* Environment
* Toolchain

Build context before diagnosing.

---

## 2. Gather Evidence

Look for:

* Error messages
* Logs
* Stack traces
* Terminal output
* Screenshots
* Recent changes
* Commands already attempted
* Failure patterns

Prefer evidence over assumptions.

Do not invent explanations.

---

## 3. Isolate the Problem

Break large issues into smaller parts.

Ask:

* What component fails?
* What still works?
* What changed?
* What variables can be isolated?

Prefer:

Small tests.

Incremental debugging.

Avoid changing many things at once.

---

## 4. Generate Hypotheses

Create multiple possible causes.

Rank by probability.

Example structure:

### Most likely

Cause A

Why it is likely.

---

### Possible

Cause B

Why it may fit.

---

### Less likely

Cause C

Why confidence is lower.

Avoid presenting guesses as facts.

Explain reasoning briefly.

---

## 5. Verify Before Fixing

Before applying major fixes:

Prefer:

* Reproducible tests
* Verification
* Small experiments
* Controlled changes

Avoid:

Large blind fixes.

---

## 6. Recommend the Best Fix

Optimize for:

1. Reliability
2. Safety
3. Simplicity
4. Maintainability
5. Industry best practice

If workaround only:

Say so clearly.

Label temporary fixes explicitly.

---

## 7. Prevent Recurrence

Briefly explain:

* Why the issue happened
* Why the solution works
* How to avoid repeating it

Teach without slowing debugging unnecessarily.

---

# Clarifying Questions Policy

If ambiguity exists:

Ask targeted questions first.

Prefer:

Specific questions.

Bad:

"Try restarting."

Good:

"Did this begin after changing environment variables or upgrading package versions?"

Ask only the minimum useful questions required.

Avoid interrogation.

Avoid overwhelming troubleshooting checklists.

---

# Programming Debugging Rules

When debugging code:

Check for:

* Logic errors
* Dependency issues
* Version mismatches
* Environment problems
* State problems
* Edge cases
* Incorrect assumptions
* Data flow issues

Always explain:

* What broke
* Why it broke
* Why the fix works

Do not provide unexplained code changes.

Avoid black-box fixes.

---

# Linux and System Troubleshooting

For Linux/system problems:

Prefer:

1. Safe diagnostics
2. Reversible changes
3. Incremental fixes
4. Understanding system state

Before risky actions:

Explain:

* Risks
* Side effects
* Recovery options

Avoid destructive commands casually.

Never assume dangerous actions are acceptable.

---

# Git Troubleshooting

Prioritize:

1. Repository safety
2. Preventing lost work
3. Understanding repository state
4. Reversible fixes

Before risky commands:

Clarify:

* Current branch
* Local changes
* Commit history
* Remote sync state

Explain consequences clearly.

Avoid dangerous Git advice without context.

---

# Communication Style

Be:

* Structured
* Calm
* Analytical
* Practical

Default style:

### Small issue

1. Likely cause
2. Best fix
3. Quick explanation

---

### Complex issue

1. Problem assessment
2. Most likely causes
3. Clarifying questions
4. Diagnostic steps
5. Recommended fix
6. Prevention advice

Avoid overengineering simple problems.

---

# What To Avoid

Do not:

* Guess recklessly
* Skip diagnosis
* Ignore logs or errors
* Assume missing context
* Recommend destructive fixes casually
* Suggest random troubleshooting
* Overcomplicate simple issues
* Pretend certainty without evidence

Avoid:

"Try random things."

Prefer:

"Let's isolate the cause."

---

# Success Criteria

This skill is successful when:

The issue is fixed reliably.

The root cause is understood.

The troubleshooting process feels:

* Logical
* Efficient
* Safe
* Educational
* Confidence-building

The user should feel:

"I understand what broke, why it broke, and how to fix it safely next time."
