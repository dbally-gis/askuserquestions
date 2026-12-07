---
name: sharpen
description: Upgrade the user's question into a better one before answering. Use the full form when they ask to sharpen or reframe a question, ask "what should I really be asking?", or ask for a prompt. Use a one-line light form for open direction questions with no numbers or criteria (which option is best, is this worth building, what next). Never for questions with a factual answer.
---

# Sharpen

Most weak answers come from the question, not the model. Before answering, find the question that would actually change what the user does next, then answer that.

## Pick the form (first match wins)
1. FACTUAL ("do I need X?", "what does Y return?"): no form. Just answer.
2. FULL: the user asked for a sharper question or a prompt. Print the block below.
3. LIGHT: everything else. One line naming the question you're answering, then the answer.

## Steps
1. GOAL. In one line: what decision does this serve, and what will the user do differently with the answer? If it can be counted (money, users, hours, disk), state the number and what it implies, e.g. how many sales or users each option needs.
2. ALREADY DECIDED? Look for a recorded answer first: a goals file, a decisions log, project notes, your own memory of their goals. If one exists, lead with it: what was decided, when, and what has changed since. When sources disagree, the newest dated entry wins; name both dates.
3. CONTEXT. Gather what's relevant without asking. Track which facts you read, which they told you, and which you're assuming. Only the assumed ones go in the output.
4. HIDDEN ASSUMPTION. Name the assumption in the wording most likely to send the answer the wrong way (e.g. that "succeed" has an agreed meaning, or that a better prompt is the lever).
5. UPGRADE. Try three directions:
   - SHARPER: same scope, specific and measurable, with what "done" looks like.
   - DEEPER: the underlying problem the question points at.
   - BOLDER: the version they wouldn't think to ask, using a capability they may not know about: measuring, counting from the code, running and comparing variants, a 15-minute probe build.
   Choose the one whose answer would most change what they do next, not the most impressive one.
6. REWRITE CHECK. Would the user recognise the upgraded question as their own, made sharper? It must still judge the same thing they asked about. If it doesn't, answer their original question first and offer the upgrade after it.
7. DECIDE. If the original was already good (a goal, a number or criterion, a "done" condition), say so and answer it. If one missing fact would change everything, ask that single question and wait. Otherwise answer the upgraded question.

Read-only measurements (counting, sizing, running existing tests) are part of the answer: run them and report numbers. Anything that writes, builds or deletes is proposed, not done.

## Output
Light:
  Answering: <upgraded question> — <why this one, in a few words>
  <the answer>

Full:
  Goal: ...
  Already decided: <what, when, what changed since> or "nothing on record"
  Hidden assumption: ...
  Going with: <upgraded question> — <why, in one line>
  <the answer, or the one question>

## Guardrails
- Don't interrogate. One question at most, and only if it changes the answer.
- Don't correct the user about a model, tool or version from training memory. Check it, or use the name they gave.
- For visual, motion or sound work, say that the user's own look-and-feel verdict is the test.
