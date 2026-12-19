---
status: Exam
tags: []
subject: Community medicine - kpark
topic: Communication For Health Education
up: 177
---

# Models of Health Education

During the past few decades, several models of [[Approaches to Health Education|Health Education]] have been developed to explain human behavior and facilitate health promotion.

### 1. Medical Model
This was the earliest model developed along the lines of bio-medical views of health and disease.
*   **Focus:** Recognition and treatment of disease (curing) and technological advances.
*   **Mechanism:** Relies on the dissemination of health information based on scientific facts.
*   **Assumption:** It assumes that people will act on the information supplied by health professionals to improve their health.
*   **Limitation:** This model ignores **social, cultural, and psychological factors**. It failed to bridge the gap between knowledge and behavior.

### 2. Motivation Model
When mere information transfer failed to produce action, this model emphasized **motivation** as the main force to translate health information into desired health action.
*   **Key Concept:** The adoption of a new behavior or idea is a process, not a single act.
*   **Stages of Change (Adoption Model):** Sociologists describe the following stages an individual passes through,:
    1.  **Awareness:** The individual gets general information about the subject/health problem.
    2.  **Motivation:** Includes interest, evaluation, and decision-making.
        *   *Interest:* Seeking detailed info.
        *   *Evaluation:* Weighing social, economic, and psychological aspects.
        *   *Decision-making:* Deciding to accept or reject the idea.
    3.  **Action/Adoption:** The individual tries the new practice.
    4.  **Internalization:** The new behavior becomes part of the individual's values.

> [!warning] Diagram Alert
> Flowchart of the Adoption Model showing steps: Awareness -> Interest -> Evaluation -> Decision Making -> Action -> Adoption

**Mnemonic for Stages:** **A**lways **I**nvite **E**very **D**octor **A**nd **I**ntern (Awareness, Interest, Evaluation, Decision-making, Action/Adoption, Internalization).

### 3. Social Intervention Model
This model addresses the limitations of the motivation model by recognizing that often the **social environment** needs changing rather than just the individual.
*   **Key Concept:** **Legitimation**. People will not readily accept a new idea until it has been approved ("legitimated") by the group to which they belong.
*   **Application:** Group support is vital for decision-making.
*   **Clinical Relevance:** In programs like [[Family Planning]], adoption of methods like vasectomy or loop insertion is significantly higher when there is group support and social approval.
*   **Requirement:** Effective application requires knowledge of human ecology and the interaction between cultural, biological, and physical environmental factors.

---

```dataviewjs
const current = dv.current();

if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);
    if (!isNaN(upValue)) {
        const subjectFolder = current.file.folder.split("/")[0];
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        const currentIndex = series.findIndex(p => p.file.path === current.file.path);
        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        let nav = "---\n**";
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }
        nav += "** &emsp; | &emsp; **";
        if (nextPage) {
            nav += `[[${nextPage.file.path}|${nextPage.up}. ${nextPage.file.name}]] →`;
        } else {
            nav += `End of Subject ⏺`;
        }
        nav += "**";
        dv.paragraph(nav);
    } else {
        dv.paragraph("ℹ️ *Enter a decimal or integer in the 'up' property to enable navigation.*");
    }
}
```
---
