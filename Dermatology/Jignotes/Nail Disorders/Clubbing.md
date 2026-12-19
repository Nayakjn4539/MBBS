---
status: pending
tags: []
subject: Dermatology
topic: Nail Disorders
up: 212
---

# Clubbing

### Definition and Clinical Presentation
Clubbing is a distinct morphological abnormality of the nails and digits characterized by the bulbous enlargement of the terminal phalanx. This structural change is accompanied by a measurable increase in the normal angle between the nail plate and the proximal nail fold (Lovibond's angle).

**Clinical Signs:**
*   **Bulbous enlargement:** The distal tips of the fingers or toes become uniformly enlarged and rounded.
*   **Angle alteration:** Loss of the normal diamond-shaped window when the dorsal surfaces of terminal phalanges of corresponding fingers are placed together. 
*   **Schamroth sign:** The obliteration of the normal diamond-shaped space between the nail beds when the distal phalanges of opposite digits are opposed. The validity and reliability of this sign are critical for the clinical diagnosis of digital clubbing.

> [!warning] Diagram Alert
> visual demonstration of normal Lovibond's angle vs. increased angle in clubbing, and a positive Schamroth window test

### Etiology and Associated Conditions
While clubbing can rarely be a familial or idiopathic finding, it is most frequently an acquired sign that points toward an underlying systemic condition. 

**Mnemonic to remember common causes:** 
Think of **CLUB**:
*   **C**yanotic heart disease
*   **L**ung disease (chronic)
*   **U**nderlying genetics / Uncommon syndromes
*   **B**ulbous fingertips

| Category | Associated Conditions & Diseases |
| :--- | :--- |
| **Pulmonary** | Chronic lung disease. |
| **Cardiovascular** | [[Cyanotic heart disease]]. |
| **Infectious** | [[HIV  AIDS\|HIV infection]]. |
| **Genetic / Inherited** | Isolated congenital nail clubbing.<br>Primary hypertrophic osteoarthropathy (pachydermoperiostosis). |
| **Systemic Syndromes** | Neonatal-onset multisystem inflammatory disease (NOMID) (associated with fever, chronic meningitis, uveitis, and deforming arthritis).<br>Hereditary sclerosing poikiloderma (associated with generalized poikiloderma, aortic stenosis, and localized skin calcinosis). |
| **Dermatologic Associations** | Can be associated with knuckle pads and Dupuytren contracture. |

### Genetic and Pathophysiologic Mechanisms
In cases of hereditary or syndrome-associated clubbing, specific gene mutations have been identified that interfere with prostaglandin metabolism:
*   **HPGD gene:** Mutations encoding NAD+-dependent 15-hydroxyprostaglandin dehydrogenase lead to isolated congenital nail clubbing. Loss-of-function mutations in 14-PGHD/HPGD also cause primary hypertrophic osteoarthropathy, presenting with digital clubbing and palmoplantar hyperhidrosis.
*   **SLCO2A1 gene:** Mutations in this prostaglandin transporter gene similarly cause primary hypertrophic osteoarthropathy accompanied by prominent digital clubbing.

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
