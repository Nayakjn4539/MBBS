---
status: pending
tags: []
subject: Pathology
topic: The Female Genital Tract
up: 810
---

# Leiomyosarcoma

### Leiomyosarcoma of the [[Uterus]]

**Epidemiology and Pathogenesis**
*   Leiomyosarcoma is a malignant proliferation of smooth muscle that arises directly from the myometrium.
*   It is the most common sarcoma of the uterus, although it constitutes only about 1% of all uterine malignancies.
*   **Origin:** It classically arises *de novo* from the mesenchymal cells of the myometrium; it does *not* arise from the malignant transformation of a pre-existing benign [[leiomyoma]].
*   **Age:** The peak incidence occurs between 40 to 60 years of age, most frequently affecting [[Chronic Cystitis#Postmenopausal Women|postmenopausal women]].

**Clinical Features**
*   Patients typically present with nonspecific symptoms making early clinical detection challenging.
*   Common manifestations include rapid uterine enlargement and abnormal uterine bleeding.

> [!warning] Diagram Alert
> Gross and microscopic comparison between a benign uterine leiomyoma and a malignant leiomyosarcoma highlighting tumor borders, presence of necrosis, and cellular mitoses

**Gross Morphology**
*   Appears as a large, bulky, soft, and fleshy mass.
*   It can present as an invasive mass embedded within the uterine wall or as a polypoid mass projecting directly into the endometrial cavity.
*   Unlike benign counterparts, the tumor is poorly demarcated and rapidly growing.
*   Distinctive macroscopic areas of hemorrhage and tumor necrosis are extremely common and highly characteristic.

**Microscopic Features (Histopathology)**
*   The tumor consists of a whorled arrangement of spindle-shaped smooth muscle cells.
*   These cells display large, hyperchromatic nuclei and prominent cellular atypia.
*   The diagnostic hallmark and primary prognostic indicator is the mitotic index, specifically the number of mitoses per high power field (HPF).
*   **Diagnostic Criteria for Malignancy:**
    *   Presence of greater than 10 mitoses per 10 HPF, with or without cytological atypia.
    *   Presence of 5 to 10 mitoses per 10 HPF, provided there is accompanying cellular atypia or the presence of epithelioid cells.
    *   The presence of definitive tumor necrosis.

> **Mnemonic for the Histological Diagnosis of Leiomyosarcoma:**
> Remember **MAN** to differentiate it from benign lesions:
> *   **M**itoses (high rate, >10/10 HPF)
> *   **A**typia (nuclear pleomorphism and hyperchromasia)
> *   **N**ecrosis (tumor cell death)

**Spread and Prognosis**
*   Leiomyosarcoma is locally invasive and biologically highly aggressive.
*   It frequently undergoes hematogenous spread, with the [[Anantomical development of lungs|lungs]] being a very common site for early [[metastasis]].
*   Local recurrence after surgical removal is common.
*   The overall prognosis is extremely poor, with a 5-year survival rate of approximately 40%. The prognosis worsens progressively as the number of mitoses per 10 HPF increases.

**Comparison: Leiomyoma vs. Leiomyosarcoma**

| Feature | Leiomyoma | Leiomyosarcoma |
| :--- | :--- | :--- |
| **Size & Demarcation** | Small, well demarcated | Large, poorly demarcated |
| **Growth Rate** | Slow growing | Rapidly growing |
| **Gross Appearance** | Firm, without significant necrosis | Soft, fleshy with hemorrhage and [[Tissue Necrosis\|necrosis]] |
| **Invasion & Spread** | Noninvasive, nonmetastatic | Locally invasive, metastatic |
| **Differentiation** | Well differentiated | Poorly differentiated |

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
