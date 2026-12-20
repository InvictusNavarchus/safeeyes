# Safe Eyes personal fork

This repository is a personal downstream fork of Safe Eyes. Preserve the ability to integrate upstream fixes and releases as personal features evolve.

Read [Personal fork maintenance](docs/personal-fork.md) before planning customizations or integrating upstream updates.

## Development and maintenance

- Keep `master` as a clean upstream mirror and develop personal customizations on `personal` or an authorized feature branch.
- Use `upstream` for the original Safe Eyes repository and `origin` for the personal repository. Keep `origin` as the default push destination.
- Use independent SemVer tags under `personal/vMAJOR.MINOR.PATCH` for verified personal milestones. Preserve upstream tags and application version metadata, and push personal tags individually to `origin` when authorized.
- Prefer existing settings, user CSS, and user plugins when they meet the requirements. When core changes are necessary, keep personal logic isolated and minimize changes at upstream integration points.
- Keep commits focused on individual reasons for change. Avoid unrelated formatting, refactoring, dependency upgrades, and file moves that increase future merge conflicts.
- Preserve upstream fixes when resolving conflicts. Review behavior on both sides of a conflict and adapt personal changes to the updated upstream implementation.
- Add regression tests when needed to protect personal behavior, and update the customization record in the maintenance guide for meaningful changes.
- Integrate upstream updates on a temporary synchronization branch, verify the result, and fast-forward `personal` once the integration is ready. Preserve merge history and avoid rebasing shared branches.
