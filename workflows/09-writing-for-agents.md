# `/writing-for-agents` — authoring and reviewing agent-facing documents

## Trigger
Use whenever creating or editing `SKILL.md`, `AGENTS.md`, project instructions, specifications, tickets, prompts, handoffs, checklists or any document an agent must follow.

## Review method
1. Identify the document's reader, invocation trigger, task and expected behavior.
2. Separate always-loaded instructions from task-specific references. Use progressive disclosure: keep the router small and load detailed guidance only when triggered.
3. State explicit triggers, inputs, ordered steps, outputs, stop conditions, approval gates and failure handling.
4. Use one canonical source for each rule. Link to it rather than repeating it in several files.
5. Apply the no-op test sentence by sentence: if removing a sentence does not change agent behavior, remove it. Do not replace useful behavior with vague brevity.
6. Avoid teaching the model generic knowledge it already has. Spend context on project-specific constraints, decisions, tools and evidence requirements.
7. Check both context load (always present in the prompt) and human cognitive load (how hard it is for the user to find the right workflow).
8. Keep skill mechanics (name, description, invocation, model/human trigger) separate from the task method where the host supports that structure.
9. Review for contradictions, duplicate rules, stale instructions, unbounded loops, hidden side effects and unsupported tool assumptions.
10. Validate by running representative behavior scenarios before and after the edit. A shorter file is not automatically a better file.

## Done when
A reader can identify when to invoke the document, perform the task, know when to stop and produce the expected artifact. No required capability, safety rule or acceptance condition has been removed.
