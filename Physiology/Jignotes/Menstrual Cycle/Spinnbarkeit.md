---
status: pending
tags: []
subject: Physiology
topic: Menstrual Cycle
up: 1042
---

# Spinnbarkeit

### Definition
**Spinnbarkeit** refers to the thin, elastic, and alkaline consistency of cervical mucus that is characteristically seen during the preovulatory phase of the menstrual cycle. 

### Characteristics of Spinnbarkeit Mucus
*   **Appearance & Texture:** Thin, clear, highly elastic, and alkaline.
*   **Stretchability:** A single drop of this cervical mucus can be stretched into a long thread measuring **10 cm or more** without breaking. 
*   **Microscopic Appearance:** When spread on a glass slide and observed under a microscope, it forms a characteristic **fern pattern**.

### Hormonal Regulation
| Phase | Dominant Hormone | Effect on Cervical Mucus |
| :--- | :--- | :--- |
| **[[Proliferative phase]]** | **[[Estrogen]]** | Induces **Spinnbarkeit** (alkaline, thin, and elastic mucus). |
| **Postovulatory phase** | **[[Progesterone]]** | Reverses Spinnbarkeit; mucus becomes thick, preventing further sperm entry. |

### Physiological and Clinical Significance
1.  **Facilitation of [[Fertilization]]:** The thin and highly elastic nature of the mucus reduces resistance, allowing **spermatozoa** to easily penetrate and travel through the cervix toward the ovum.
2.  **Indicator of ovulation:**
    *   Assessing the elasticity of cervical mucus is a reliable clinical method to track the fertile window and determine the timing of ovulation.
    *   Maximum stretchability is observed just prior to **[[ovulation]]**.
    *   A sudden *decrease* in elasticity indicates that ovulation has already occurred, driven by the postovulatory rise in progesterone levels.

> [!warning] Diagram Alert
> Illustration showing the stretch test of Spinnbarkeit cervical mucus between two fingers, alongside a microscopic view of the fern pattern

*Mnemonic for Spinnbarkeit characteristics:*
**E-S-P-N**
*   **E** - **Estrogen** driven.
*   **S** - **Stretchable** to 10 cm or more (Spinnbarkeit).
*   **P** - Permeable to **spermatozoa**.
*   **N** - Nature is alkaline (neutralizes vaginal acidity).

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
