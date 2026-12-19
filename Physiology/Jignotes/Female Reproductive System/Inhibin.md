---
status: pending
tags: []
subject: Physiology
topic: Female Reproductive System
up: 1031
---
# Inhibin

### Inhibin in the Female Reproductive System

Inhibin is a crucial polypeptide hormone primarily involved in the negative feedback regulation of the [[hypothalamo-pituitary-ovarian axis]] in females. Its primary role is the suppression of [[follicle-stimulating hormone]] (FSH) release from the anterior pituitary gland. 

#### Sources of Secretion
In the female reproductive system, inhibin is primarily synthesized and secreted by:
*   **[[Granulosa cells]]**: Located within the developing ovarian follicles during the follicular phase of the [[menstrual cycle]].
*   **[[Corpus luteum]]**: Following [[ovulation]], the remaining follicular cells transform into the corpus luteum, which continues to secrete inhibin during the luteal phase.

*(Note: In the male reproductive system, inhibin is secreted by the [[Sertoli cells]] of the testes).*

#### Structure and Types
Inhibin is a heterodimeric glycoprotein composed of two distinct subunits: an alpha (Î±) subunit and a beta (Î²) subunit. The beta subunit has two variants: Î²A and Î²B. This structural difference gives rise to two specific types of inhibin:
1.  **Inhibin A**: Composed of one Î± subunit and one Î²A subunit (Î±Î²A).
2.  **Inhibin B**: Composed of one Î± subunit and one Î²B subunit (Î±Î²B). Inhibin B is the primary FSH-regulating peptide during the early stages of follicular development.

*Note: If two beta subunits combine (e.g., Î²AÎ²B, Î²AÎ²A, Î²BÎ²B), they form a structurally related hormone called **[[Feedback mechanism of the HPO axis#Activin|Activin]]**, which has the opposite effect (stimulating FSH release).*

#### Physiological Functions and Mechanism of Action
*   **Negative Feedback on FSH**: The hallmark physiological action of inhibin is its direct action on the anterior pituitary gland to suppress the synthesis and secretion of FSH. 
*   **Selectivity**: Unlike [[estrogen]] and [[progesterone]], which can suppress both FSH and [[luteinizing hormone]] ([[Luteinizing Hormone#Luteinizing Hormone|Luteinizing Hormone]]), inhibin selectively inhibits FSH without significantly affecting LH secretion.
*   **Follicular Development**: By suppressing FSH, inhibin plays a critical role in preventing the overstimulation of the [[ovaries]] and ensures that usually only a single dominant follicle fully matures and ovulates during a standard menstrual cycle.

> [!warning] Diagram Alert
> Flowchart illustrating the negative feedback loop of the Hypothalamo-Pituitary-Ovarian axis, specifically highlighting Granulosa cells secreting Inhibin to inhibit FSH release from the Anterior Pituitary

#### Dynamics During the Menstrual Cycle

The secretion of the two forms of inhibin fluctuates distinctly across the phases of the menstrual cycle:

| Feature | Inhibin B | Inhibin A |
| :--- | :--- | :--- |
| **Subunit Composition** | Î± and Î²B | Î± and Î²A |
| **Primary Source** | Developing Granulosa cells | Corpus luteum |
| **Peak Secretion Phase** | Early to mid-follicular phase | Mid-luteal phase |
| **Primary Function** | Regulates the early recruitment of follicles by suppressing FSH | Suppresses FSH to prevent new follicle recruitment while a pregnancy is possible |

> **Mnemonic for Inhibin Peaks in Females:**
> *   **Inhibin B** peaks **B**efore ovulation (Follicular Phase).
> *   **Inhibin A** peaks **A**fter ovulation (Luteal Phase).


---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
