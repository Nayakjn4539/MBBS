---
status: pending
tags: []
subject: Pathology
topic: Lower Urinary Tract And Male Genital System
up: 735
---

# Exstrophy of the Bladder

Exstrophy of the bladder (also documented as exostrophy) is an important congenital developmental anomaly affecting the lower urinary tract and the male genital system. 

#### Associated Congenital Malformations
*   **[[Epispadias]]**: Exstrophy of the bladder is classically and strongly associated with epispadias. 
*   **Anatomical defect**: In epispadias, the opening of the [[urethra]] is abnormally located on the superior surface of the penis.
*   **Embryological origin**: This associated defect occurs due to the abnormal positioning of the genital tubercle during fetal development.

> [!warning] Diagram Alert
> anatomical illustration showing the superior urethral opening in epispadias and its anatomical continuity with an exposed exstrophic bladder defect

#### Pathological Complications and Neoplastic Risk
The exposed mucosa in exstrophy of the bladder undergoes reactive histological changes that predispose the patient to specific malignancies over time:
*   **Glandular Metaplasia**: The exposed bladder mucosa undergoes glandular metaplasia as a morphological adaptation.
*   **Malignant Transformation**: This specific metaplastic change makes patients with exstrophy of the bladder highly susceptible to developing Adenocarcinoma of the bladder. 
*   *Note:* Overall, [[adenocarcinoma]] is a rare histological variant of urinary bladder cancer, making this specific association a high-yield pathological concept.

#### Summary of Key Associations

| Feature | Description |
| :--- | :--- |
| **Associated Genital Defect** | Epispadias (superior opening of the urethra) |
| **Embryological Defect** | Abnormal positioning of the genital tubercle |
| **Mucosal Adaptation** | Glandular metaplasia |
| **Malignant Risk** | Adenocarcinoma of the bladder |

**Mnemonic:**
To easily recall the high-yield associations for exams, use the memory aid **"EX-E-A"**:
*   **EX**strophy of the bladder
*   **E**pispadias (defect of the genital tubercle)
*   **A**denocarcinoma (arising from glandular metaplasia)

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
