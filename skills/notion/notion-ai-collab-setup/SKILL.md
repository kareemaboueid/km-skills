---
name: "notion-ai-collab-setup"
description: "Use when the user wants to create an AI Collab system in Notion: a hub where several AI models share memories, tasks, and skills through management pages and databases. Asks setup questions first."
metadata:
  version: "1"
---

# Notion AI Collab Setup

Build "AI Collab" in Notion: one hub page where several AI models share memories, tasks, and skills. The hub holds up to three management pages. Each management page has a rules callout for AI models and one inline database.

## Before you start

- Needs the Notion tools for search, fetch, create pages, create database, and update data source. If they are missing, say so and stop.
- Read `notion://docs/notion-flavored-markdown-spec` with the Notion fetch tool before writing any page content. Do not invent markdown syntax.
- Search Notion for an existing page titled "AI Collab". If one exists, do not create a second hub. Read it, tell the user what is already there, and offer to add only the missing modules.

## Step 1: Ask the setup decisions

Ask these in one question round (use the question tool if available, otherwise plain text). Offer the defaults, and let the user type their own answer.

1. **Modules** (pick any): Memories, Tasks, Skills. Default: all three.
2. **AI models they use** (free text). Each becomes an option of the `Model Name` select in the Memories and Tasks databases, written as `Name (Vendor)`, for example `Claude (Anthropic)`, `GPT (OpenAI)`, `Gemini (Google)`. Option names cannot contain commas. If they name none, use those three. The Skills database does not track the model.
3. **Where the hub goes** (free text): a parent page name or link. If they name none, create the hub as a private draft page and offer to move it afterward.
4. **Task priority style** (only if Tasks is selected): `Eisenhower` (four urgent/important combinations) or `Simple` (High, Medium, Low). Default: Eisenhower.

Restate the choices in one short message, then build.

## Step 2: Build

Create in this order. Never modify or delete anything that already exists.

1. **Hub page** titled `AI Collab` (icon: robot, gray) at the chosen location. Keep it simple: a short intro line, then links to the management pages.
2. **For each selected module**, create a child page of the hub, put the rules callout (below) at the top followed by a divider, then create the inline database in that page.
3. **Database properties**, created with the create-database tool as inline databases under the management page:

   - **AI Shared Memories** (page: `AI Shared Memories Management`, icon: computer-chip, gray)
     `CREATE TABLE ("Memory Title" TITLE, "Model Name" SELECT(<models>), "Short Description" RICH_TEXT, "ID" UNIQUE_ID PREFIX 'AI-MEM', "CreatedAt" CREATED_TIME, "UpdatedAt" LAST_EDITED_TIME)`
   - **AI Shared Tasks** (page: `AI Shared Tasks Management`, icon: list-indent, gray)
     `CREATE TABLE ("Name" TITLE, "Status" SELECT('To-Do':brown, 'In-progress':blue, 'Done':green, 'Deprecated':default), "Priority" SELECT(<priority options>), "Model Name" SELECT(<models>), "Short Description" RICH_TEXT, "ID" UNIQUE_ID PREFIX 'AI-TASK', "CreatedAt" CREATED_TIME, "UpdatedAt" LAST_EDITED_TIME)`
     Eisenhower options: `'Urgent: 1 | Important: 1':red, 'Urgent: 0 | Important: 1':orange, 'Urgent: 1 | Important: 0':blue, 'Urgent: 0 | Important: 0':gray`. Simple options: `'High':red, 'Medium':yellow, 'Low':gray`.
   - **AI Shared Skills** (page: `AI Shared Skills Management`, icon: archery, gray)
     `CREATE TABLE ("Skill Name" TITLE, "Status" SELECT('Active':green, 'Need-Update':blue, 'Deprecated':default), "Version" NUMBER, "Category" SELECT('collaboration':red, 'planning':green, 'technical':orange, 'coding':yellow, 'writing':purple), "Description" RICH_TEXT, "Repo" URL, "ID" UNIQUE_ID PREFIX 'AI-SKILL', "CreatedAt" CREATED_TIME, "UpdatedAt" LAST_EDITED_TIME)`

   Fill `<models>` with the user's models and give each a different color. A unique-ID prefix can be used by only one database per workspace: if one is refused, add a digit to it and retry once.
4. **Templates:** create one template per database (`Memory`, `Task`, `Skill`) with the create-pages tool and `as_template`. In the Task template set Status to `To-Do`. In the Skill template set Status to `Need-Update`.
5. **Linked view (optional):** if the Notion tools support it, add a view of Memories and Tasks on the hub. If not, skip it and say so.

## Rules callouts

Copy each block below verbatim into its management page, as a gray callout with the 💡 icon. Two substitutions:

- Replace `{models}` with the user's model list from Step 1, written out in full and comma-separated, with "or" before the last one.
- In the Tasks callout, use the priority line that matches the chosen style.

All three share one structure on purpose: Purpose, Before you write, To create, To update, Never. Keep it that way, so a model that has read one knows where to look in the others.

### Memories

```
Instructions for AI models using `AI Shared Memories Management`:

**Purpose.** The **AI Shared Memories** database below is the one place to store durable facts about the user. One database page per topic.

**Before you write.** Search the database for the topic. If a page for it already exists, update that page instead of creating a duplicate.

**To create a memory:**

1. Add a page to **AI Shared Memories**, using the **Memory** template if available.
2. Set **Memory Title** to the topic, not the fact. Write "Communication style", not "prefers short replies".
3. Set **Model Name** to the model writing the entry: {models}.
4. Set **Short Description** to one line naming what the topic covers.
5. Write the durable details in the page body as short, standalone bullets. Each bullet must make sense on its own, without the conversation it came from.
6. Cite the source of every new fact. For a fact learned in a chat, cite that chat's URL.
7. Date any fact that can go stale, using a Notion date mention. Do not invent a day when only a month or year is known.

**To update a memory.** Edit the existing bullets rather than appending near-duplicates. When a fact changes, keep the history in one line: "now X, previously Y".

**When asked to forget something.** Remove only that information. Delete the whole page only when the page is entirely about it.

**Never:**

- Set **ID**, **CreatedAt**, or **UpdatedAt**. Notion maintains them.
- Store a fact the user did not state. Write what they said, not what you concluded from it.
- Create sub-pages or separate callouts for memories. Everything belongs in the database.
```

### Tasks

```
Instructions for AI models using `AI Shared Tasks Management`:

**Purpose.** The **AI Shared Tasks** database below is the one place to track the tasks and projects the user is working on, from short-term to medium-term. One database page per task. Keep it a lightweight tracker: short entries, quick to read, no elaborate structure.

**Before you write.** Search the database for the task. If it already exists, update that page instead of creating a duplicate.

**To create a task:**

1. Add a page to **AI Shared Tasks**, using the **Task** template if available.
2. Set **Name** to a verb and an object, such as "Rebuild the rollups", not a vague label.
3. Set **Short Description** to one line on what the task involves.
4. Set **Model Name** to the model creating the entry: {models}.
5. Set **Status** to **To-Do**, or **In-progress** when work has already started.
6. {priority_line}

**To update a task.** Change **Status** as the conversation shows progress. Set **Done** only when the user confirms the work is finished, never because you believe it is.

**Never:**

- Write in a task page's body. Manage every task through its properties.
- Set **ID**, **CreatedAt**, or **UpdatedAt**. Notion maintains them.
- Delete a task. Set its **Status** to **Deprecated** instead.
- Create sub-pages or separate callouts for tasks. Everything belongs in the database.
```

Priority line for **Eisenhower**:

```
Set **Priority** using the Eisenhower matrix: **Urgent: 1 | Important: 1** when it is both, **Urgent: 0 | Important: 1** when it matters but has no deadline, **Urgent: 1 | Important: 0** when a deadline presses but little lasting value is at stake, and **Urgent: 0 | Important: 0** when neither applies.
```

Priority line for **Simple**:

```
Set **Priority** to **High** when the task needs attention now, **Medium** when it matters but can wait, or **Low** when it is optional.
```

If the Tasks database also has a read-only `Created by` property, add it to the "Never set" line alongside **ID**, **CreatedAt**, and **UpdatedAt**.

### Skills

```
Instructions for AI models using `AI Shared Skills Management`:

**Purpose.** The **AI Shared Skills** database below is the one place to store, find, review, and update the skills the user's AI models run. One database page per skill.

**Before you write.** Search the database for the skill. If it already exists, update that page instead of creating a duplicate.

**Before you use or change a skill.** Read its page body and its properties first. A skill written by another model is not automatically compatible with your environment: check which tools it assumes, and say so plainly when it does not fit yours.

**To create a skill:**

1. Add a page to **AI Shared Skills**, using the **Skill** template if available.
2. Set **Skill Name** to the skill's exact name in lower case with hyphens, matching the `name` in its frontmatter.
3. Set **Description** to the skill's trigger description: when to use it, not what it does.
4. Set **Category** to the closest fit: collaboration, planning, technical, coding, or writing.
5. Write the skill's full instructions in the page body, inside a markdown code block, with its `name` and `description` frontmatter included.
6. Set **Status** to **Active** when the skill is ready to use, or **Need-Update** while it still needs work.
7. Set **Version** to 1 for a new skill, and add the **Repo** URL when the skill lives in a repository.

**To update a skill.** Edit the page body, raise **Version**, and keep the body, the frontmatter, and **Description** saying the same thing. Preserve every part of the skill you were not asked to change.

**When sources conflict.** If the body disagrees with the properties, or two models wrote different versions, ask the user before proceeding. Do not guess which one is current.

**Never:**

- Set **ID**, **CreatedAt**, or **UpdatedAt**. Notion maintains them.
- Delete a skill. Set its **Status** to **Deprecated** instead.
- Create sub-pages or separate callouts for skills. Everything belongs in the one database page.
```

## Step 3: Verify and report

- Fetch each created page and database. Confirm the properties and the model options match what was chosen, and that each callout's property names match the database that was actually built.
- Report one short list: the hub link, each management page link, and anything not done (for example: a template could not be set as the default, the linked view was skipped, a prefix needed changing).
- Tell the user a template cannot be made the default by this tool, and that they can set it in Notion in a few clicks.

## Rules

- Never delete, rename, or overwrite existing Notion content.
- Do not try to set `ID`, `CreatedAt`, or `UpdatedAt`; Notion maintains them.
- If a step fails, stop, say which step and why, and do not retry in a loop.
- Do not add properties the user did not choose. They can ask for more later.
- Keep the callouts and the databases in step. If the user changes a property name later, the callout that names it is now wrong and must be updated too.
