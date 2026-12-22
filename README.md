# AI pull requests on GitHub, January 2025 to December 2026

How many public GitHub pull requests carry a visible mark of an AI coding agent. Counts come from GitHub's search API, read on 23 December 2026.

Write-up: [How Many GitHub Pull Requests Are Made by AI? 29% Say So](https://scriptxeno.github.io/posts/ai-pull-requests-github-statistics/) (ScriptXeno).

## Files

- `weekly-counts.csv`: 25 full weeks (one a month, plus the week of 14 December 2026). All public pull requests, those with any mark, and each agent. A pull request with two marks counts once in `any_agent_mark`.
- `projects-2026-12.csv`: the same searches on 14 large projects, pull requests opened 1 to 21 December 2026.
- `sample-summary.txt`: merge rates, time to merge and repository size for a sample of 4,799 pull requests from 24 random moments between 30 November and 6 December 2026.
- `weekly_counts.py`, `sample.py`, `sample_repos.py`, `sample_summary.py`: the scripts (Python standard library and a signed-in GitHub CLI). The searches behind each agent are at the top of `weekly_counts.py`.

The sampled pull requests themselves are not published, because they name people.

## Limits

This is a minimum. Private repositories, agents with their signature turned off and pasted code can't be counted. Marks also change: Codex stopped putting its link in descriptions in November 2025, and by December 2026 about a third of Claude Code's pull requests had only the `claude/` branch name. Counts drift down by about 1% as repositories are deleted.

## Licence

Code MIT. Data CC BY 4.0: cite "ScriptXeno, AI pull requests on GitHub, December 2026" and link the post.
