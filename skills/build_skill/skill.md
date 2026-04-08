# Skill: Build a New Skill

Purpose:
Provide a structured method for creating new skills in this repository.

Steps:

1. Create a directory under `skills/`
2. Name it using snake_case
3. Create a `skill.md` file
4. Define the following sections:

   - Purpose
   - Inputs
   - Outputs
   - Procedure
   - Examples
   - Failure modes

5. If the skill involves code:
   - include a `scripts/` folder
6. If the skill involves reasoning:
   - include worked examples

Skill template:

```text
skills/<skill_name>/
├── skill.md
├── examples/
├── resources/
└── scripts/
```

Best practices:
- Keep skills small and composable
- Avoid giant monolithic skills
- Prefer reusable primitives