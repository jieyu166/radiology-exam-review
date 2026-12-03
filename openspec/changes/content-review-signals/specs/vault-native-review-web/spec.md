## ADDED Requirements

### Requirement: Show explanation review status on revealed questions

After a question is revealed, the website SHALL render a review-status label inside the `vault-question-back` block, after the answer badge and correction notice and before the reference block and the explanation body. When the record frontmatter `checked` is boolean `true` or the string `true` (case-insensitive), the label SHALL be a small `vault-explanation-status reviewed` element reading `醫師已覆核`. Otherwise (`false`, absent, or any other value) the label SHALL be a `vault-explanation-status unreviewed` badge reading `AI 詳解・未覆核`. Before reveal, no review-status label SHALL be rendered. Concept pages SHALL NOT render this label.

#### Scenario: Unchecked explanation

- **WHEN** a user reveals a question whose record frontmatter has `checked: false`
- **THEN** the back block contains `AI 詳解・未覆核` before the explanation body

#### Scenario: Reviewed explanation

- **WHEN** a user reveals a question whose record frontmatter has `checked: true`
- **THEN** the back block contains `醫師已覆核` and does not contain `AI 詳解・未覆核`

##### Example: checked values

| frontmatter `checked` | Label |
| --------------------- | ----- |
| `true` | 醫師已覆核 |
| `"TRUE"` | 醫師已覆核 |
| `false` | AI 詳解・未覆核 |
| absent | AI 詳解・未覆核 |

#### Scenario: Not yet revealed

- **WHEN** a question is rendered with `revealed` false
- **THEN** the output contains neither `AI 詳解・未覆核` nor `醫師已覆核`
