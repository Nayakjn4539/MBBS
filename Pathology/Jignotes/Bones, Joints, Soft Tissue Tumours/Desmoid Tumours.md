---
status: pending
tags: []
subject: Pathology
topic: Bones, Joints, Soft Tissue Tumours
up: 987
---
# Desmoid Tumours

### Desmoid Tumour (Deep Fibromatosis)

*Please note: While the core classification, biologic behavior, and basic treatment modalities of desmoid tumours are derived directly from the provided sources, detailed genetic, topographic, and morphological characteristics below incorporate outside medical knowledge to provide a comprehensive, exam-ready answer. You may want to independently verify the outside information.*

#### Definition and Biologic Behaviour
A desmoid tumour (also known as deep fibromatosis) is a type of soft tissue neoplasm. According to the [[World Health Organization#World Health Organization|World Health Organization]] (WHO) classification of soft tissue tumours, it is categorized as an **intermediate, locally aggressive** neoplasm. 
*   **Locally Destructive:** These tumours are highly infiltrative and destroy adjacent normal tissues.
*   **Recurrence:** They have a strong tendency to recur locally after surgical removal.
*   **Metastasis:** Unlike frank sarcomas, desmoid tumours do **not** metastasise to distant sites.

#### Classification Based on Topography (Location)
*(Note: This specific topographic subclassification is from outside medical knowledge).*
*   **Abdominal Fibromatosis:** Typically arises from the musculo-aponeurotic structures of the anterior abdominal wall. It is most commonly seen in women during or following pregnancy.
*   **Intra-abdominal Fibromatosis:** Arises in the mesentery or pelvic walls. It is often strongly associated with [[Familial Adenomatous Polyposis]] (FAP) and its variant, Gardner syndrome.
*   **Extra-abdominal Fibromatosis:** Arises in the musculature of the shoulder, chest wall, back, and thigh. It affects men and women equally.

#### Pathogenesis and Genetics
*(Note: This genetic data is from outside medical knowledge).*
*   Most sporadic cases harbour somatic mutations in the **CTNNB1 gene** (which encodes for beta-catenin).
*   Syndromic cases are linked to germline mutations in the **APC gene** (associated with Familial Adenomatous Polyposis). 
*   Both mutations lead to the stabilization and nuclear accumulation of beta-catenin, ultimately driving unregulated cellular proliferation.

> [!warning] Diagram Alert
> flowchart showing the Wnt/beta-catenin signaling pathway mutation leading to fibroblastic proliferation in desmoid tumours

#### Morphology
*(Note: Detailed gross and microscopic features are from outside medical knowledge).*

**Gross Features**
*   Appears as a poorly circumscribed, unencapsulated, and highly infiltrative mass.
*   The cut surface is extremely firm, rubbery, and grey-white (grossly resembling scar tissue).
*   Can grow to massive sizes (often exceeding 10 cm in diameter).

**Microscopic Features**
*   Composed of plump, uniform spindle cells (predominantly [[Scleroderma|fibroblasts]] and myofibroblasts).
*   Cells are arranged in broad, sweeping fascicles that aggressively infiltrate adjacent skeletal muscle and adipose tissue.
*   Abundant dense, collagenous [[Pathogenesis of Atherosclerosis|extracellular matrix]] is present between the cells.
*   *Key negative findings:* The lesion lacks significant nuclear atypia, pleomorphism, and abnormal mitoses (which is the primary way to differentiate it from a malignant fibrosarcoma).

#### Treatment and Prognosis
*   **Management:** They are generally treated by **wide surgical excision**. However, because of their infiltrative and poorly demarcated borders, achieving negative surgical margins is clinically challenging.
*   **Prognosis:** Due to their locally aggressive nature, they frequently recur at the primary site. Since they lack metastatic potential, the primary morbidity and mortality stem entirely from local tissue destruction and the compression of vital surrounding structures.

#### Differential Diagnosis

| Feature | Benign Fibroma | Desmoid Tumour | Fibrosarcoma |
| :--- | :--- | :--- | :--- |
| **Behaviour** | Benign, well-circumscribed | Intermediate, locally aggressive | Malignant, aggressive |
| **Infiltration** | Absent (pushes adjacent tissue) | Highly infiltrative | Highly infiltrative |
| **Cellular Atypia** | Absent | Absent to mild | Marked pleomorphism, frequent mitoses |
| **Metastasis** | Never | Never | Frequent (usually haematogenous) |

#### Mnemonic to Remember Desmoid Tumours
**D-E-S-M-O-I-D**
*   **D** - **D**estructive locally
*   **E** - **E**xcision (wide) is the surgical treatment of choice
*   **S** - **S**oft tissue neoplasm composed of spindle cells
*   **M** - **M**etastasis does **not** occur
*   **O** - **O**ften recurs locally
*   **I** - **I**nfiltrative growth pattern
*   **D** - **D**eep fibromatosis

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
