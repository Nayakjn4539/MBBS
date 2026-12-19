---
status: pending
tags: []
subject: Anatomy
topic: Female Genitalia
up: 741
---

# Skene's Glands

### Skene's Glands (Paraurethral Glands)

**Definition and Overview**
Skene's glands, anatomically termed the paraurethral glands and sometimes classified under the lesser vestibular glands, are accessory sex glands of the female reproductive system. 

*   **Eponym:** They are named after Alexander Johnston Chalmers Skene (1838–1900), a prominent gynaecologist from New York, USA.
*   **Homology:** In terms of embryological and functional homology, Skene's glands in the female represent the equivalent of the male [[prostate gland]]. 

### Anatomical Location and Drainage
The glands are intimately associated with the distal [[urethra]] and the external genitalia:
1.  **Vestibular Context:** The female urethra opens into the vestibule of the vagina. 
2.  **Urethral Orifice Position:** The external urethral orifice is situated approximately 2.5 cm below the clitoris and directly above the vaginal orifice.
3.  **Duct Openings:** The ducts of Skene's glands (paraurethral ducts) open bilaterally on each side of the lateral margins of the external urethral orifice. 

### Anatomical Summary

| Feature | Description |
| :--- | :--- |
| **Primary Anatomical Name** | Paraurethral glands |
| **Eponym** | Skene's glands |
| **Classification** | Female accessory sex glands / Lesser vestibular glands |
| **Male Homologue** | Prostate gland |
| **Location of Ducts** | Lateral margins of the external urethral orifice |
| **Location of Urethral Orifice** | Vestibule of the vagina (2.5 cm below clitoris) |

> [!warning] Diagram Alert
> Female external genitalia focusing on the vestibule of the vagina showing the external urethral orifice and the bilateral openings of the ducts of Skene's glands

### Mnemonic
To easily remember the male homologue of Skene's glands:
**S**kene's **P**araurethral = **S**ame as **P**rostate.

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
