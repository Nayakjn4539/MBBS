---
status: pending
tags: []
subject: Physiology
topic: Menstrual Cycle
up: 1038
---

# LH Surge

The LH surge refers to a dramatic and sudden increase in the secretion of [[luteinizing hormone]] (LH) from the anterior pituitary gland, which serves as the primary hormonal trigger for [[ovulation]] during the menstrual cycle.

### Timing and Mechanism
The LH surge typically occurs late in the follicular phase, approximately on the 12th to 14th day of a standard 28-day menstrual cycle. 

*   **Early to Mid-Follicular Phase:** Initially, low levels of [[estrogen]] and [[progesterone]] exert a **negative feedback** effect on the [[Adrenal Gland\|hypothalamus]] and anterior pituitary, keeping the secretion of [[Gonadotropin-Releasing Hormone|GnRH]], LH, and [[follicle-stimulating hormone]] (FSH) in check.
*   **Late Follicular Phase:** As the dominant ovarian follicle (the [[Graafian follicle]]) matures, its [[granulosa cells]] and [[theca cells]] produce rapidly increasing amounts of estrogen.
*   **The Feedback Switch:** Between the 11th and 13th days of the cycle, peak estrogen levels are reached. This high, sustained concentration of estrogen reverses its usual inhibitory role and exerts a **positive feedback effect** on GnRH secretion from the hypothalamus and directly on the anterior pituitary.
*   **The Surge:** This positive feedback results in a massive, rapid release of LH (and a smaller concurrent FSH surge). 

> [!warning] Diagram Alert
> Flowchart demonstrating the hormonal feedback loop of the menstrual cycle, specifically highlighting the transition from negative feedback to positive feedback by high estrogen levels leading to the LH surge and subsequent ovulation

### Physiological Actions of the LH Surge
The LH surge initiates a cascade of critical events in the ovary:
1.  **Follicular Rupture & Ovulation:** It stimulates the final maturation of the oocyte and causes the rupture of the ovarian follicle, releasing the ovum into the abdominal cavity. This ovulation typically occurs within 24 to 48 hours after the surge begins (specifically on the 13th to 15th day of the cycle).
2.  **Formation of the Corpus Luteum (Luteinization):** Following ovulation, the LH surge drives the transformation of the ruptured follicle's remaining granulosa cells and theca cells into the [[corpus luteum]].
3.  **Hormonal Shift:** It stimulates the newly formed corpus luteum to begin secreting large amounts of progesterone (along with estrogen and [[inhibin]]). This sharp rise in progesterone prepares the endometrium for potential implantation (the [[secretory phase]]) and re-establishes **negative feedback**, shutting down further LH and FSH release.

### Clinical Significance
*   **Indicators of Ovulation:** Estimation of LH levels in the pre-ovulatory period is a highly reliable clinical and at-home method to predict ovulation. Over-the-counter ovulation predictor kits (OPKs) detect this urinary LH surge to help time intercourse for conception.
*   **Anovulation:** Failure to achieve a sufficient estrogen peak or a failure of the pituitary to respond with an LH surge results in anovulation (lack of ovulation), a primary cause of infertility. 
*   **Oral Contraceptives:** Combined [[oral contraceptive pills]] contain synthetic estrogen and progesterone that maintain a constant negative feedback on the anterior pituitary, completely suppressing the LH surge and thereby preventing ovulation.

### Summary of Hormonal Feedback in the Menstrual Cycle

| Phase of Cycle | Dominant Hormone | Feedback on Hypothalamus/Pituitary | Result |
| :--- | :--- | :--- | :--- |
| **Early Follicular** | Low Estrogen | Negative | Gradual rise in FSH/LH to stimulate follicle |
| **Late Follicular** | High Estrogen | Positive | **LH Surge** (and FSH surge) |
| **Luteal** | High Progesterone | Negative | Suppression of GnRH, LH, and FSH |

> **Mnemonic for the LH Surge:**
> **L**H **S**urge makes the egg **L**eave the **S**ac! 
> (Triggered when **E**strogen **E**levates **E**xtremely)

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
