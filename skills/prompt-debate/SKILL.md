---
name: prompt-debate
description: Write a generation prompt by debate. Two advocates each write a full prompt and argue for it; a judge scores both on fixed criteria, picks the stronger one, and only the winner is sent to the generator. Use when a generated result (an image, copy, code or an agent prompt) is important enough that comparing two drafts first is worth the extra step.
---

# Prompt debate

Only the winning prompt is ever sent to the generator. The steps run in order.

## Roles

- **Advocate A (fidelity first):** the prompt keeps every fact and reference element exact. It favours accuracy over flair.
- **Advocate B (distinctive result):** the prompt aims for the most striking, specific result the brief allows, still using only real facts and references.
- **Judge:** scores, picks, sends the winner and checks the output. The judge never writes a prompt.

If your agent supports subagents, run each role as its own subagent with only its role text and the brief. If not, run the roles one after another in the same session and label each block clearly. Advocates do not see the judge's scores before they argue.

## Steps

1. **Brief.** Write one file with the goal, the facts you may use (only facts you were given or have verified; never invent one), the constraints, and the reference inputs (paths or URLs). If a fact the goal needs is missing, stop and ask for it.
2. **Write.** Advocate A and Advocate B each write one complete prompt from the brief, each in its own file. Each prompt names every reference input by position or name, for example "Image 1 is the product; Image 2 is for style only".
3. **Argue.** Each advocate reads the other's prompt and writes its argument in at most 120 words: why its own prompt will give a better result for the goal, answering the other's strongest point. Neither advocate changes its prompt in this step.
4. **Judge.** The judge scores each prompt from 0 to 10 on four criteria:
   - **Clarity:** one meaning per instruction, and no contradictions.
   - **Detail:** a specific subject, setting, materials, sizes and colours, with no filler.
   - **Reference use:** each reference input is named, and its facts are kept.
   - **Constraints:** every stated limit is followed.

   The judge writes one sentence per score, adds the totals, and picks the higher total. A tie goes to the prompt with the higher reference-use score. The judge saves a judgment file with the scores, the winner and the reasons.
5. **Generate.** Send only the winning prompt to the generator, with the reference inputs attached in the order the prompt names them. Refuse to run if any score, the winner or the judgment file is missing.
6. **Check.** The judge compares the output with the reference inputs and the constraints. If the output fails, make one retry with one fix sentence added to the winning prompt. If the retry also fails, stop: report the item and do not try a third time.
7. **Report.** For each item, give both totals, the winner, the check result and the output path.

## Rules

- No prompt reaches the generator before step 5.
- The judge never writes or edits a prompt.
- An advocate never judges its own prompt.
- An invented fact fails the item, whatever the scores.
