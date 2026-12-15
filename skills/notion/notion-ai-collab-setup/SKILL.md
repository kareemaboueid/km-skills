---
name: "notion-ai-collab-setup"
description: "Use when the user wants to create an AI Collab system in Notion: a hub where several AI models share memories, tasks, and skills through management pages and databases. Asks setup questions first."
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
2. **AI models they use** (free text). Each becomes an option of the `Model Name` select, written as `Name (Vendor)`, for example `Claude (Anthropic)`, `GPT (OpenAI)`, `Gemini (Google)`. Option names cannot contain commas. If they name none, use those three.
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
     `CREATE TABLE ("Name" TITLE, "Status" SELECT('Active':green, 'Need-Update':blue, 'Deprecated':default), "Version" NUMBER, "Overview" RICH_TEXT, "Repo" URL, "Skill md File" FILES, "Model Name" SELECT(<models>), "ID" UNIQUE_ID PREFIX 'AI-SKILL', "CreatedAt" CREATED_TIME, "UpdatedAt" LAST_EDITED_TIME)`

   Fill `<models>` with the user's models and give each a different color. A unique-ID prefix can be used by only one database per workspace: if one is refused, add a digit to it and retry once.
4. **Templates:** create one template per database (`Memory`, `Task`, `Skill`) with the create-pages tool and `as_template`. In the Task template set Status to `To-Do`. In the Skill template set Status to `Need-Update`.
5. **Linked view (optional):** if the Notion tools support it, add a view of Memories and Tasks on the hub. If not, skip it and say so.

## Rules callouts

Write each callout as a gray callout with the 💡 icon. Replace `{models}` with the user's model list.

**Memories:**
> Instructions for AI models using `AI Shared Memories Management`: Use the inline database below as the one place for durable memories. Create one database page per topic, not standalone sub-pages. Before creating a memory, check whether the topic exists and update it instead. Set **Memory Title** to the topic, not the fact (for example "Communication style"). Set **Model Name** to the model that wrote it: {models}. Put a brief **Short Description** in the property and the durable details as short standalone bullets in the page body. Cite the conversation or source for each new fact. Date facts that may go stale. Leave **ID**, **CreatedAt**, and **UpdatedAt** alone. When asked to forget something, remove only that information, unless the whole page is about it.

**Tasks:**
> Instructions for AI models using `AI Shared Tasks Management`: Use the database below as the one place for tasks and projects the user is working on. Keep it a lightweight tracker: quick, simple, concise. Create one database page per task. Before creating one, check whether it exists and update it instead. Do not write in a task page's body; manage everything through properties. Give each task a concise **Name**, set **Model Name** to the model that created it ({models}), add a brief **Short Description**, and set **Priority**{priority_note}. Create and update tasks and their **Status** from the conversation. Never delete a task: set its status to Deprecated. Leave **ID**, **CreatedAt**, and **UpdatedAt** alone.

Use `{priority_note}` = `using the Eisenhower matrix` for Eisenhower, or empty for Simple.

**Skills:**
> Instructions for AI models using `AI Shared Skills Management`: Use the database below to store, find, review, and update skills used by the user's AI models. Create one database page per skill, with no sub-pages. Before creating a skill, search for an existing entry and update it instead. Before using or changing a skill, read its current instructions and properties; do not assume a skill written by another model works in your environment. Store the skill's instructions in the page body or the **Skill md File** property. Set **Model Name** to the model that created it ({models}), add an **Overview**, and set **Status** to Active when ready or Need-Update if it needs work. Keep **Version** current. Use Deprecated for skills that should stop being used; never delete a skill. If sources conflict or compatibility is unclear, ask the user. Leave **ID**, **CreatedAt**, and **UpdatedAt** alone.

## Step 3: Verify and report

- Fetch each created page and database. Confirm the properties and the model options match what was chosen.
- Report one short list: the hub link, each management page link, and anything not done (for example: a template could not be set as the default, the linked view was skipped, a prefix needed changing).
- Tell the user a template cannot be made the default by this tool, and that they can set it in Notion in a few clicks.

## Rules

- Never delete, rename, or overwrite existing Notion content.
- Do not try to set `ID`, `CreatedAt`, or `UpdatedAt`; Notion maintains them.
- If a step fails, stop, say which step and why, and do not retry in a loop.
- Do not add properties the user did not choose. They can ask for more later.
