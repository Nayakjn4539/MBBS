---
status: pending
tags: []
subject: Pathology
topic: Central Nervous System
up: 1071
---

# Ependymoma

### Definition and Origin
An ependymoma is an uncommon primary glial tumor derived from the layer of epithelium that lines the ventricles and the central canal of the spinal cord (the ependymal cells).

### Epidemiology and Location
The location of the tumor varies characteristically depending on the age group:
*   **In Children and Young Adults (< 20 years):** The tumor typically occurs as a posterior fossa tumor, most commonly arising from the roof or floor of the fourth ventricle and filling the ventricular cavity. 
*   **In Adults:** It most frequently involves the spinal cord, specifically localizing in the lumbosacral spine and the filum terminale. 
*   **Other Sites:** Less commonly, it can arise in the lateral ventricles or the third ventricle, and rarely in the extraneural soft tissue of the sacrococcyx.

> [!warning] Diagram Alert
> anatomical locations of ependymoma in children versus adults highlighting the fourth ventricle and lumbosacral spine

### Pathogenesis and Genetics
*   While the exact etiology is complex, there is a possible molecular association being examined between spinal ependymomas and the NF2 gene (Neurofibromatosis type 2).

### Clinical Features
*   **Obstructive hydrocephalus:** Due to its classic location in the fourth ventricle, the tumor frequently blocks the flow of [[cerebrospinal fluid]], leading to signs of raised intracranial pressure and hydrocephalus.
*   The biologic behavior is typically that of a slow-growing tumor progressing over a period of years. 

### Morphologic Features
#### Gross Pathology
*   The tumor is generally well-circumscribed, solid, papillary, and friable, occasionally showing cystic areas.
*   Despite being demarcated, complete surgical removal is often impossible due to its hazardous proximity to vital brainstem structures like the medulla and pons.

#### Microscopic Pathology
*   The tumor is densely cellular, composed of uniform [[Simple diffusion|epithelial cells]] (ependymal cells).
*   **Architectural Patterns:**
    *   **Perivascular pseudorosettes:** A highly characteristic diagnostic hallmark where tumor cells are arranged radially around a central blood vessel.
    *   **True Rosettes and Canals:** Tumor cells can also form true ependymal rosettes (cells arranged around a central empty lumen) and canaliculi.
*   **Cytological Details:**
    *   **Blepharoplasts:** Under high magnification, tiny rod-shaped structures can be demonstrated in the cytoplasm of the tumor cells using a PTAH stain (Phosphotungstic acid-hematoxylin). These represent the basal bodies of cilia.

> [!warning] Diagram Alert
> microscopic appearance of perivascular pseudorosettes showing tumor cells radially arranged around a central blood vessel

### Histologic Variants
There are distinct variants of ependymomas with specific locations and prognostic implications:

**1. Myxopapillary ependymoma**
*   **Demographics & Location:** Common in adults; characteristically arises in the region of the cauda equina from the filum terminale.
*   **Microscopy:** Composed of papillae with a core of dilated [[blood vessels]] covered by 1-2 layers of cuboidal cells. The fibrovascular stroma frequently undergoes mucoid degeneration (myxoid change).
*   **Prognosis:** It is a slow-growing tumor with a generally better prognosis, highly dependent on the completeness of surgical resection.

**2. Subependymoma**
*   **Demographics & Location:** Usually seen in middle-aged or elderly patients, arising in the fourth ventricle or lateral ventricles.
*   **Microscopy:** Characterized by small, multiple, symptomless solid nodules (sometimes calcified) displaying a diffuse proliferation of subependymal fibrillary astrocytes and ependymal cells. 
*   **Complications:** If they grow large enough, they can also lead to [[hydrocephalus]].

**3. Anaplastic ependymoma**
*   **Microscopy:** A high-grade aggressive variant (WHO Grade III/IV) displaying increased cell density, a high mitotic rate, areas of tumor necrosis, and cellular dedifferentiation.

### Biologic Behavior, Spread, and Prognosis
*   **Spread:** The tumor has a pronounced tendency to disseminate through the cerebrospinal fluid (Organization Of Nervous System) pathways.
*   **Prognosis:** Overall prognosis is heavily influenced by the ability to surgically excise the mass; poor surgical accessibility (such as invasive growth into the brainstem) and CSF dissemination complicate the clinical outcomes.

### Summary: Age vs. Location

| Feature | Children/Young Adults | Adults |
| :--- | :--- | :--- |
| **Most Common Location** | Fourth ventricle (Intracranial) | Lumbosacral spine and Filum terminale |
| **Typical Subtype/Variant** | Classic Ependymoma | Myxopapillary ependymoma |
| **Primary Clinical Presentation** | Obstructive hydrocephalus | Lower extremity/spinal compression symptoms |

### Mnemonic
To easily recall the most testable facts about Ependymomas, remember **EPENDYMA**:
*   **E** - **E**pendymal cell origin
*   **P** - **P**erivascular pseudorosettes / **P**TAH stain shows blepharoplasts
*   **E** - **E**xtends via CSF (CSF dissemination)
*   **N** - **N**F2 gene possible association (spinal tumors)
*   **D** - **D**ifficult to resect completely (near pons/medulla)
*   **Y** - **Y**oung children (commonly in the 4th ventricle)
*   **M** - **M**yxopapillary variant (filum terminale location)
*   **A** - **A**dults (commonly in the spinal cord)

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
