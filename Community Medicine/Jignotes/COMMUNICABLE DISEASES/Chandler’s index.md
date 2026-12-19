---
status: pending
tags: []
subject: Community Medicine
topic: COMMUNICABLE DISEASES
up: 157
---

### Chandler’s Index

**Definition**
Chandler’s index is an epidemiological indicator used to estimate the intensity of **[[Hookworm Infection]]** (Ancylostomiasis) in a community. It is defined as the **average number of hookworm eggs per gram of feces** for the *entire* community (not just the infected persons).

**Methodology**
*   The egg count is usually determined using the **Kato-Katz technique**.
*   It serves as a quantitative measure of the worm burden, which is more clinically significant than the mere prevalence rate (percentage of people infected).

**Interpretation of Chandler’s Index**
The public health significance of the hookworm burden is graded as follows:

| Average Eggs Per Gram (EPG) | Interpretation / Public Health Significance |
| :--- | :--- |
| **Less than 200** | Not significant / No public health problem |
| **200 – 250** | Potential danger |
| **250 – 300** | Minor public health problem |
| **More than 300** | **Major / Important public health problem** |

*[Sources: 138, 1070, 1112]*

**Uses**
1.  **Comparing Worm Loads:** To compare the severity of infection across different population groups or geographical areas.
2.  **Impact Evaluation:** To assess the effectiveness of control measures, particularly after mass treatment (e.g., assessing the reduction in egg output).

**Clinical Relevance**
A high Chandler’s index in a community suggests a high worm load. Since hookworms suck blood, a high index correlates strongly with the prevalence of severe **[[Iron Deficiency Anemia]]** and growth retardation in the population, especially among children and pregnant women.

**Mnemonic**
To remember the cutoff for a major problem:
> **"Chandler Hates 300 Worms"**
*   **Chandler:** Chandler's Index
*   **Hates:** **H**ookworm
*   **300:** The cutoff value (>300) for a **Major** problem.

> [!warning] Diagram Alert
> Life cycle of Hookworm showing eggs passed in feces which are counted for this index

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
