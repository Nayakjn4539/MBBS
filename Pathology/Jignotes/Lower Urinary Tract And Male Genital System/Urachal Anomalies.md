---
status: pending
tags: []
subject: Pathology
topic: Lower Urinary Tract And Male Genital System
up: 736
---

# Urachal Anomalies

### Urachal Anomalies and Urachal Rests

[[Adenocarcinoma]] of the [[urinary bladder]] is a rare malignant epithelial tumor. One of its known associations is that it can arise from **urachal rests**. 

*Please note: The following detailed classification and embryological information regarding urachal anomalies is derived from external medical knowledge beyond the provided material, and you may want to independently verify this information.*

### Embryology of the Urachus
During fetal development, the **allantois** connects the fetal [[bladder]] to the umbilicus and yolk sac. As the fetus develops, the allantois normally obliterates and becomes a solid fibrous cord known as the **urachus** (which forms the **median umbilical ligament** in adults). Failure of this normal obliteration process leads to various urachal anomalies.

> [!warning] Diagram Alert
> embryological development of the urachus showing the allantois connecting the fetal bladder to the umbilicus and the four types of incomplete obliteration

### Classification of Urachal Anomalies
There are four main types of congenital urachal anomalies resulting from defective obliteration of the tract. 

| Anomaly Type | Patent/Open End(s) | Key Clinical Presentation |
| :--- | :--- | :--- |
| **Patent Urachus** | Both (Umbilicus & Bladder) | Urine leaking from the umbilicus in neonates |
| **Urachal Cyst** | Neither (Central cavity open) | Painful lower abdominal mass; high infection risk |
| **Urachal Sinus** | Umbilical end | Umbilical discharge (mucus or pus) |
| **Urachal Diverticulum**| Bladder end | Usually asymptomatic; outpouching at bladder dome |

#### 1. Patent Urachus
*   **Pathology:** Complete failure of obliteration. The entire tubular tract between the dome of the bladder and the umbilicus remains open.
*   **Clinical Feature:** Presents classically in neonates with **urine discharge from the umbilicus**.
*   **Complications:** Increased risk of recurrent [[Treatment of Urinary Tract Infections|urinary tract infections]] due to an open conduit to the outside environment.

#### 2. Urachal Cyst
*   **Pathology:** Both the umbilical and bladder ends of the urachus obliterate normally, but a central fluid-filled cavity persists.
*   **Clinical Feature:** Often asymptomatic unless it becomes infected. When infected, it can present as a painful, palpable lower abdominal mass situated between the umbilicus and the symphysis pubis.
*   **Complications:** Can rupture, form an abscess, or cause localized [[peritonitis]].

#### 3. Urachal Sinus
*   **Pathology:** The distal (umbilical) end remains open while the proximal (bladder) end obliterates.
*   **Clinical Feature:** Presents as a small opening or dimple at the umbilicus that may discharge mucus or purulent fluid if it becomes infected.

#### 4. Urachal Diverticulum
*   **Pathology:** The proximal (bladder) end remains open while the distal umbilical end obliterates.
*   **Clinical Feature:** Usually asymptomatic and found incidentally on imaging. It forms a blind-ending outpouching at the dome of the urinary bladder.

### Complications and Neoplasia
*   **Infections:** Any urachal remnant can become infected, leading to an acute abdomen, localized abscess, or umbilical discharge.
*   **Malignant Transformation:** As noted previously, urachal rests can undergo glandular metaplasia and eventually give rise to **adenocarcinoma** of the urinary bladder. This is a critical distinction in urologic pathology: while most primary bladder cancers are transitional cell (urothelial) carcinomas, malignant tumors arising at the bladder dome from the urachus are characteristically adenocarcinomas.

### Mnemonic
**"URACHUS"**
*   **U**mbilical discharge (seen in patent urachus/sinus)
*   **R**emnant of the allantois
*   **A**denocarcinoma risk (specifically at the bladder dome)
*   **C**ysts can form (painful abdominal mass)
*   **H**igh risk of UTIs
*   **U**sually obliterates normally into the median umbilical ligament
*   **S**inus, Cyst, Diverticulum, or Patent (the 4 types of anomalies)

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
