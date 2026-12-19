---
status: pending
tags: []
subject: Pathology
topic: Central Nervous System
up: 1070
---

# Pilocytic Astrocytoma

### Overview and Definition
Pilocytic astrocytoma is a relatively common, benign, and slow-growing central nervous system tumor derived from astrocytes. It is the most common primary brain tumor encountered in the pediatric population and is classified as a **WHO Grade I** tumor, indicating a highly favorable prognosis and an indolent clinical course. 

### Epidemiology and Location
*   **Age Group:** Predominantly affects children and young adults.
*   **Most Common Site:** [[Cerebellum]] (frequently presents as a cerebellar mass).
*   **Other Locations:** Optic nerve pathway (often presenting as optic nerve gliomas), third ventricle, and brainstem.

### Etiopathogenesis and Genetics
The development of a pilocytic astrocytoma is strongly associated with specific genetic alterations:
*   **[[Malignant Melanoma|BRAF V600E mutation]]:** A well-documented mutation seen in a subset of these tumors.
*   **[[Neurofibromatosis type 1]] (NF1):** Tumors arising in the [[optic nerve]] are heavily associated with this genetic syndrome.

### Morphological Features

#### Gross Appearance and Neuroimaging
*   The tumor is characteristically well-circumscribed, contrasting sharply with the infiltrative nature of higher-grade gliomas.
*   **Classic Presentation:** Appears as a well-demarcated cystic lesion with a distinct mural nodule (a solid tumor mass attached to the wall of the cyst). 

> [!warning] Diagram Alert
> gross morphology and radiological mri appearance of a cerebellar cystic lesion with an enhancing mural nodule

#### Microscopic Features
The histopathology is highly characteristic and exam-yield:
1.  **Architecture:** The tumor displays a biphasic growth pattern, alternating between densely cellular areas and loose, microcystic areas.
2.  **Cellular Morphology:** Composed of fusiform (spindle-shaped) pilocytic astrocytes that possess unusually long, thin, "hair-like" wavy fibrillary processes.
3.  **Rosenthal Fibers:** The diagnostic hallmark. These are thick, brightly eosinophilic, corkscrew or worm-like intracytoplasmic inclusions consisting of clumped [[intermediate filaments]].
4.  **Eosinophilic Granular Bodies:** Droplet-like hyaline masses often found scattered throughout the tumor stroma.
5.  **Absence of High-Grade Features:** Unlike aggressive astrocytomas, there is typically a lack of brisk [[mitosis]], endothelial proliferation, or serpentine necrosis.

> [!warning] Diagram Alert
> microscopic field showing long hair like astrocytes mixed with bright pink corkscrew shaped rosenthal fibers and eosinophilic granular bodies

### Immunohistochemistry (IHC)
| Biomarker | Result | Significance |
| :--- | :--- | :--- |
| **GFAP** (Glial Fibrillary Acidic Protein) | **Positive** | Confirms the tumor is of glial origin (specifically astrocytes). |

### Clinical Features
Due to its common location in the cerebellum and slow growth, it usually presents with:
*   Symptoms of increased intracranial pressure (headache, nausea, vomiting) due to obstructive [[hydrocephalus]].
*   Cerebellar signs such as ataxia and dysmetria.
*   Visual disturbances if the optic nerve is involved.

### High-Yield Summary & Mnemonic

Use the mnemonic **PILOT** to remember the key features of a Pilocytic Astrocytoma:

*   **P** - **P**ediatric population (Most common childhood CNS tumor)
*   **I** - **I** (WHO Grade **I** - benign, excellent prognosis)
*   **L** - **L**umps in a cyst (cystic lesion with a mural nodule)
*   **O** - e**O**sinophilic Rosenthal fibers & **O**ptic nerve/cerebellum location
*   **T** - **T**hick hair-like processes (Pilo = hair)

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
