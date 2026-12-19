---
status: pending
tags: []
subject: Pathology
topic: Central Nervous System
up: 1068
---

# Astrocytoma

**Astrocytomas** are the most common type of gliomas, representing a significant proportion of primary intracranial tumors. They originate from astrocytes, which are star-shaped [[neuroglial cells]] within the central nervous system. 

### Epidemiological and Clinical Features
*   **Age & Location**: 
    *   **Adults**: Commonly present in the cerebral hemispheres during the 3rd to 6th decades of life.
    *   **Children and Young Adults**: Frequently arise in the [[cerebellum]], [[optic nerve]], and brainstem.
*   **Behavior**: They have a marked tendency to progress from low-grade to higher grades of anaplasia over time.
*   **Immunohistochemistry**: Astrocytomas characteristically express glial fibrillary acidic protein (GFAP), an intermediate filament specific to glial cells.

> [!warning] Diagram Alert
> Flowchart illustrating the progression of astrocytomas from low-grade well-differentiated lesions to high-grade Glioblastoma Multiforme

### WHO Classification and Grading
The [[World Health Organization#World Health Organization|World Health Organization]] (WHO) classifies astrocytomas into four tiers or grades (I to IV) based on key histological features: nuclear pleomorphism, mitoses, endothelial proliferation, and necrosis. 

*Mnemonic for Astrocytoma Grading:* **AMEN**
*   **A**typia (Pleomorphism)
*   **M**itoses
*   **E**ndothelial proliferation (Microvascular proliferation)
*   **N**ecrosis

| WHO Grade | Diagnosis | Key Histological Criteria | Prognosis |
| :--- | :--- | :--- | :--- |
| **Grade I** | [[Pilocytic Astrocytoma]] | Lack of AMEN features; benign, circumscribed. | Excellent, slow-growing. |
| **Grade II** | Diffuse Astrocytoma | **A**typia present. Lack of M, E, N. | Evolves slowly over years. |
| **Grade III** | Anaplastic Astrocytoma | **A**typia + **M**itoses. Lack of E, N. | Rapid clinical deterioration. |
| **Grade IV** | Glioblastoma Multiforme | **A**typia + **M**itoses + **E**ndothelial proliferation + **N**ecrosis. | Highly malignant, poor prognosis. |

### 1. Pilocytic Astrocytoma (WHO Grade I)
*   **Epidemiology**: Most common benign CNS tumor in children.
*   **Common Sites**: Cerebellum, third ventricle, and optic nerve.
*   **Gross Appearance**: Usually presents as a well-circumscribed cystic lesion with a solid mural nodule.
*   **Microscopic Features**:
    *   Composed of fusiform, bipolar pilocytic astrocytes with long, wavy fibrillary processes.
    *   **Rosenthal fibers**: Thick, elongated, corkscrew-shaped eosinophilic processes of astrocytes.
    *   Presence of eosinophilic granular bodies and microcysts.
    *   No necrosis or significant mitotic activity.

### 2. Diffuse Astrocytoma (WHO Grade II)
*   **Epidemiology**: Most common form of low-grade glioma, typically occurring in the 3rd to 4th decades of life.
*   **Gross Appearance**: Poorly defined, grey-white tumor that distorts the underlying brain tissue and merges imperceptibly with surrounding structures.
*   **Microscopic Features**:
    *   Composed of well-differentiated astrocytes separated by a variable fibrillary background of astrocytic processes.
    *   Displays mild to moderate nuclear pleomorphism (atypia) but lacks mitoses, necrosis, and endothelial proliferation.
    *   Subtypes include *fibrillary* (most common), *gemistocytic*, and *protoplasmic* patterns.

### 3. Anaplastic Astrocytoma (WHO Grade III)
*   **Gross Appearance**: Shows a more variegated appearance with grey-white areas and softer yellow zones, often distorting adjacent normal brain.
*   **Microscopic Features**:
    *   Marked hypercellularity and pronounced cellular pleomorphism (fusiform cells, small round cells, giant cells).
    *   Frequent mitoses and vascular proliferation are present.
    *   *Crucial Distinction*: Unlike Grade IV, it lacks frank tumor necrosis.

### 4. Glioblastoma Multiforme (WHO Grade IV)
*   **Epidemiology**: The most common and most lethal primary malignant CNS tumor in adults.
*   **Gross Appearance**: 
    *   Highly infiltrative, necrotic, and hemorrhagic mass.
    *   Characteristically crosses the midline via the [[corpus callosum]], producing a bilateral butterfly lesion.
*   **Microscopic Features**:
    *   Extreme cellular anaplasia and marked pleomorphism with multinucleated tumor giant cells.
    *   **Pseudopalisading necrosis**: Geographic or serpentine areas of necrosis surrounded by a densely packed palisading layer (regimentation) of malignant tumor cells.
    *   **Microvascular endothelial proliferation**: Piled-up endothelial cells bulging into vascular lumens, occasionally forming ball-like structures known as glomeruloid bodies. 

> [!warning] Diagram Alert
> Microscopic illustration comparing the histological features of Pilocytic Astrocytoma highlighting Rosenthal fibers versus Glioblastoma Multiforme highlighting pseudopalisading necrosis and glomeruloid bodies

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
