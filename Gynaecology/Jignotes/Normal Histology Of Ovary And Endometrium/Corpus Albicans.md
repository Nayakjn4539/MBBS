---
status: pending
tags: []
subject: Gynaecology
topic: Normal Histology Of Ovary And Endometrium
up: 19
---

# Corpus Albicans

The corpus albicans (Latin for "white body") is the regressed form of the [[corpus luteum]]. It represents the final stage of the follicular life cycle in the absence of fertilization. It is essentially a scar tissue remnant on the surface of the ovary.

#### **Formation (Pathogenesis)**
*   **Luteolysis:** If fertilization does not occur, the corpus luteum has a fixed lifespan of approximately 12–14 days. After this period, it undergoes a degenerative process known as **luteolysis**.
*   **Regression:** The secretory cells of the corpus luteum degenerate, and the structure is invaded by fibroblasts.
*   **Scarring:** The glandular tissue is replaced by fibrous connective tissue, forming the corpus albicans.

#### **Histological Features**
*   **Composition:** It is composed of a mass of dense **hyaline connective tissue** (collagen).
*   **Cellularity:** It is largely acellular. The granulosa lutein cells and theca lutein cells undergo apoptosis and autolysis.
*   **Vascularity:** It is avascular. The rich capillary network that supported the corpus luteum regresses and disappears.
*   **Appearance:**
    *   **Macroscopic:** It appears as a small, white, convoluted scar on the surface of the ovary.
    *   **Microscopic:** It looks like a cloud-shaped mass of eosinophilic (pink-staining) material with few nuclei, surrounded by the ovarian stroma.
*   **Persistence:** The scar tissue may persist within the ovarian stroma for several months or even years before being completely absorbed by the stromal tissue.

> [!warning] Diagram Alert
> Histology of the ovary showing the transition from a large, vascular Corpus Luteum to a small, white, hyalinized Corpus Albicans

#### **Hormonal and Physiological Significance**
The transition from corpus luteum to corpus albicans has profound effects on the endometrium and the [[menstrual cycle]]:

1.  **Cessation of Hormones:** The formation of the corpus albicans signifies the cessation of [[progesterone]] and [[estrogen]] secretion by the ovary.
2.  **Menstruation:** The sharp decline in these hormones removes the support for the secretory endometrium. This withdrawal leads to ischemia, shedding of the endometrial lining, and the onset of **menstruation**.
3.  **FSH Release:** The drop in estrogen and progesterone removes the negative feedback inhibition on the anterior pituitary. This allows Follicle Stimulating Hormone (FSH) levels to rise again, recruiting a new cohort of follicles for the next cycle.

#### **Comparison: Corpus Luteum vs. Corpus Albicans**

| Feature | Corpus Luteum | Corpus Albicans |
| :--- | :--- | :--- |
| **Origin** | Formed from the ruptured [[Graafian follicle]] | Formed from the degenerated corpus luteum |
| **Color** | Yellow (due to lutein pigment) | White (due to collagen/scar tissue) |
| **Function** | Secretes Progesterone, Estrogen, and [[Inhibin]] | Non-functional (scar tissue) |
| **Vascularity** | Highly vascular | Avascular |
| **Fate** | Degenerates if no pregnancy (Luteolysis) | Eventually absorbed by ovarian stroma |

#### **Mnemonic**
To remember the difference between Corpus Luteum and Corpus Albicans:
*   **L**uteum = **L**ife (supports pregnancy/alive with hormones) & **L**emon (Yellow).
*   **A**lbicans = **A**ll gone (Hormones gone) & **A**lbino (White).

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
