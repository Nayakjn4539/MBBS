---
status: pending
tags: []
subject: Pathology
topic: Central Nervous System
up: 1072
---

# Medulloblastoma

Medulloblastoma is a highly malignant, poorly differentiated embryonal neoplasm of the Central Nervous System. It is derived from the granular cells of the [[cerebellum]], which are of neuroectoderm origin. 

#### Epidemiology and Location
*   **Age of Onset:** It is the most common primary malignant CNS tumor in children. It accounts for 20-25% of all childhood brain tumors. However, approximately 25% of cases can also occur in adults (typically over the age of 20 years).
*   **Site of Origin:** Medulloblastoma is exclusively located in the cerebellum. 
    *   In children, three-fourths of the tumors characteristically involve the midline or the cerebellar vermis, often in the region of the roof of the fourth ventricle. 
    *   In adults, they may arise in the cerebellar hemispheres.

#### Morphologic Features

**Gross Pathology**
*   The tumor typically protrudes into the fourth ventricle as a soft, grey-white mass.
*   It often invades the surface of the cerebellum.
*   The tumor grows rapidly and demonstrates a prominent desmoplastic response.

**Microscopic Pathology**
*   **Cellular appearance:** It is a hypercellular tumor composed of small, poorly-differentiated cells (often termed a small round blue cell tumor). 
*   The cells have round to oval, carrot-shaped nuclei with ill-defined, scanty cytoplasm.
*   **Growth pattern:** The tumor cells have a tendency to form linear chains that infiltrate through the cerebellar cortex and aggregate beneath the pia-subarachnoid space.
*   **Rosette Formation:** A classic diagnostic feature is the presence of Homer-Wright rosettes (pseudorosettes), where the tumor cells are concentrically arranged around a central space containing delicate argyrophilic fibrils (neuritic processes) of the tumor cells.
*   **Differentiation:** The tumor can show differentiation into glial elements or neuronal elements.

> [!warning] Diagram Alert
> Microscopic illustration of a Medulloblastoma showing a highly cellular background of small round blue cells with carrot-shaped nuclei, and several Homer-Wright rosettes centered around an eosinophilic fibrillary core.

#### Spread and Metastasis
Medulloblastoma is characterized by its aggressive nature and distinctive patterns of spread:
1.  **Local and CSF Dissemination:** It invades locally and spreads rapidly via the [[cerebrospinal fluid]] (CSF) to the meninges, ventricles, and subarachnoid space. 
2.  **Drop metastasis:** A characteristic phenomenon where tumor cells shed into the CSF and travel down the spinal canal, establishing metastatic deposits in the cauda equina or along the spinal cord.
3.  **Extraneural Metastasis:** It has a pronounced tendency for widespread hematogenous metastases to extraneural sites, most notably to the bone, [[Anantomical development of lungs|lungs]], liver, vertebrae, pelvis, and [[lymph nodes]].

#### Prognosis and Treatment
*   If untreated, the prognosis is very poor due to its rapid growth and dissemination.
*   However, the tumor is exquisitely sensitive to [[Breast - Radiotherapy|radiotherapy]].

#### Summary of Key Clinicopathological Features

| Feature | Description |
| :--- | :--- |
| **Origin** | Granular cells of the cerebellum (Neuroectoderm) |
| **Most Common Demographic** | Children (most common malignant CNS tumor in this group) |
| **Primary Location** | Midline cerebellar vermis, roof of fourth ventricle |
| **Microscopy** | Small round blue cells, carrot-shaped nuclei, Homer-Wright rosettes |
| **Mode of Spread** | Readily spreads via cerebrospinal fluid causing drop metastasis |
| **Treatment Response** | Highly radiosensitive |

#### Mnemonic for Medulloblastoma
**MEDULLO**
*   **M**idline mass in the cerebellum (Vermis)
*   **E**mbryonal/Ectodermal origin
*   **D**rop metastasis (spreads via CSF to cauda equina)
*   **U**ndifferentiated small round blue cells
*   **L**inear chains of cells infiltrating the cortex
*   **L**ittle cytoplasm (scanty cytoplasm, carrot-shaped nuclei)
*   **O**utstandingly sensitive to radiation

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
