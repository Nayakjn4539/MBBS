---
status: pending
tags: []
subject: Pathology
topic: Lower Urinary Tract And Male Genital System
up: 750
---

# Epispadias

**Epispadias** is a rare congenital malformation of the male genital tract characterized by the abnormal anatomical location of the urethral meatus. 

#### Pathological Features and Etiology
*   **Location:** The opening of the [[urethra]] is situated on the *superior surface* (dorsal aspect) of the penis.
*   **Embryological Defect:** The condition arises due to the abnormal positioning of the genital tubercle during early embryonic development.

#### Clinical Associations
*   **Bladder Exstrophy:** Epispadias is highly associated with bladder exstrophy, a severe developmental anomaly where the [[urinary bladder]] protrudes through a defect in the anterior abdominal wall. 

> [!warning] Diagram Alert
> illustration showing the normal anatomy of the penis compared to the dorsal urethral opening in epispadias and the ventral opening in hypospadias

#### High-Yield Comparison: Epispadias vs. Hypospadias
For exam purposes, it is critical to differentiate epispadias from the more common anomaly, hypospadias.

| Feature | Epispadias | [[Hypospadias]] |
| :--- | :--- | :--- |
| **Urethral Opening** | Superior (dorsal) surface of the penis | Inferior (ventral) surface of the penis |
| **Embryological Defect** | Abnormal positioning of the genital tubercle | Failure of the urethral folds to close |
| **Major Association** | Bladder exstrophy | Generally an isolated defect |

*Mnemonic to remember the anatomical locations:*
*   **E**pispadias = **E**xposed to the **E**ye (Superior/Dorsal surface) and associated with **E**xstrophy.
*   ***Hypo*spadias** = *Hypo* means below (Inferior/Ventral surface).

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
