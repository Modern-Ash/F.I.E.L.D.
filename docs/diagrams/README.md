# F.I.E.L.D. workflow board

[Español](README.es.md) · [Interactive board](field-board.html)

Explore the five stages, their inputs and outputs, human decision gates, handoffs, return paths, artifact lifecycle and ceremonies. Open `field-board.html` in a browser. It works offline and includes English and Spanish. GitHub displays HTML source; download the file to open it locally.

## Import into Miro

1. Download the repository as a ZIP and extract it.
2. Open a Miro board. Choose the language folder under `docs/diagrams/miro/`.
3. Drag each `.mmd` file onto the canvas. Alternatively, copy its Mermaid code and use Miro's Mermaid diagram option.
4. Arrange the overview first, then the five stage diagrams, artifact lifecycle and ceremonies. Group them into frames as useful.
5. Add engagement-specific owners and evidence links only after confirming them with the people involved.

Miro documents Mermaid import and native shape editing in [Create Mermaid diagrams](https://help.miro.com/hc/en-us/articles/37794558249234-Create-Mermaid-diagrams). Availability can depend on the Miro environment. These files have not been imported into a live Miro board as part of this change.

## Diagram index

| File | View |
|---|---|
| [01](miro/en/01-overview.mmd) | Stage sequence and decision gates |
| [02](miro/en/02-frame.mmd) | Frame the mission |
| [03](miro/en/03-investigate.mmd) | Investigate the work |
| [04](miro/en/04-engineer.mmd) | Engineer the intervention |
| [05](miro/en/05-launch.mmd) | Launch a bounded loop |
| [06](miro/en/06-deliver.mmd) | Deliver, operate and learn |
| [07](miro/en/07-artifact-lifecycle.mmd) | Create, review, hand off and decide |
| [08](miro/en/08-ceremonies.mmd) | Decision and learning conversations |

## How to read the board

The stage contracts define outputs. Input mappings and return paths are guidance derived from the playbook and templates. A gate is a human decision, never an automatic approval. A stage may be skipped only with a recorded rationale and evidence that exit conditions are met. Missing inputs remain unresolved. The ceremony view groups decision moments and does not prescribe a fixed calendar.

The initialized workspace creates templates and records. Working artifacts live in `.field/artifacts/<artifact-id>.md`, with supporting evidence and decisions in `.field/evidence.md` and `.field/decisions.md`. Use the [artifact flow guide](../en/artifact-flow.md) for exact commands and confirmation behavior.

## Sources and maintenance

This board is a proposed documentation snapshot based on [stage contracts](https://github.com/Modern-Ash/F.I.E.L.D./blob/fd0a87ee17408bf0b236a337b5d8e213bf4cc360/contracts/stages.json), [artifact contracts](https://github.com/Modern-Ash/F.I.E.L.D./blob/fd0a87ee17408bf0b236a337b5d8e213bf4cc360/contracts/artifacts.json), the [playbook](https://github.com/Modern-Ash/F.I.E.L.D./blob/fd0a87ee17408bf0b236a337b5d8e213bf4cc360/docs/en/guides/end-to-end-playbook.md) and [ceremonies](https://github.com/Modern-Ash/F.I.E.L.D./blob/fd0a87ee17408bf0b236a337b5d8e213bf4cc360/docs/en/ceremonies.md). It does not record real approvals or pilot results. When contracts or guidance change, update both language versions and the Mermaid files and HTML together.
