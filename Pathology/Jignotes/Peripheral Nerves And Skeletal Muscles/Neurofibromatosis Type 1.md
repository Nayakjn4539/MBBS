---
status: pending
tags: []
subject: Pathology
topic: Peripheral Nerves And Skeletal Muscles
up: 1019
---


# Neurofibromatosis Type 1 (NF1)

### Overview and Genetics
Neurofibromatosis type 1 (abbreviated as NF1), also known as von Recklinghausen disease, is a hereditary autosomal dominant disorder that primarily affects the [[Examination of the Newborn#Nervous System|nervous system]], soft tissue, bones, and skin. 

*   **Genetic Mutation:** It occurs following a mutation of the neurofibromin 1 gene located on chromosome 17q11.2.
*   **Pathogenesis:** Normally, neurofibromin acts as a tumor suppressor gene whose primary function is to inhibit the p21 RAS oncoprotein.
*   **Mechanism of Disease:** In the absence of the inhibitory control of the RAS oncoprotein due to the gene mutation, the cell loses its growth regulation, leading to uncontrolled cellular proliferation and the subsequent development of multiple neoplasms.

> [!warning] Diagram Alert
> Flowchart showing the molecular pathogenesis of NF1: Mutation in chromosome 17q11.2 -> Loss of neurofibromin -> Uninhibited RAS oncoprotein activity -> Uncontrolled cellular proliferation -> Formation of neurofibromas.

### Clinical Features
Patients with von Recklinghausen disease exhibit a high degree of variable expressivity (manifestations can range from simple skin spots to severely disfiguring tumors and bone defects). The classic clinical presentation is characterized by a specific triad, along with other associated systemic features.

**The Classic Triad:**
1.  **Multiple cutaneous neurofibromas:** Fleshy, nodular tumors growing along small cutaneous nerves or visceral sympathetic nerves.
2.  **Café au lait spots:** Numerous brownish, hyperpigmented macular skin lesions.
3.  **Pigmented iris hamartomas:** Clinically referred to as Lisch nodules.

**Other Associated Neoplasms and Conditions:**
*   Optic nerve glioma
*   [[Meningioma]]
*   [[General Medicine/Jignotes/Endocrine/Pheochromocytoma]] (tumor of the [[adrenal medulla]])
*   Skeletal deformities

> **Mnemonic for NF1 Features:**
> **"17 CAFE N"**
> *   **17:** Chromosome **17** (Also, "von Recklinghausen" has exactly 17 letters!)
> *   **C:** **C**afé-au-lait spots
> *   **A:** **A**utosomal dominant
> *   **F:** **F**ibromas (Neurofibromas)
> *   **E:** **E**ye lesions (Lisch nodules / Optic gliomas)
> *   **N:** **N**eurofibromin defect

### Pathological Morphology

#### Gross Appearance
*   **General Features:** The tumors are unencapsulated, producing a fusiform enlargement of the affected peripheral nerve.
*   **Plexiform neurofibroma:** A pathognomonic variant associated with NF1. It involves a group of nerves or presents as multiple, oval, and irregular swellings along the length of a major nerve trunk (e.g., the sciatic nerve). 

#### Microscopic Features
*   **Cellular Pattern:** Composed of bundles and interlacing fascicles of delicate, elongated spindle-shaped cells.
*   **Nuclear Morphology:** The cells characteristically possess wavy nuclei.
*   **Stroma:** The cellular areas are separated by loose collagen fibers and abundant extracellular mucoid material.
*   **Nerve Fibers:** Residual nerve fibers (also called neurites) can be demonstrated running through the tumor mass.

> [!warning] Diagram Alert
> Microscopic drawing of a neurofibroma showing interlacing bundles of spindle-shaped cells with wavy nuclei embedded in a pale, mucoid background matrix with scattered residual nerve fibers.

### Immunohistochemistry (IHC)
To confirm the histological diagnosis and distinguish it from other spindle cell tumors, specific markers are utilized:
*   **Epithelial membrane antigen (EMA):** Positive.
*   **[[Tumour Markers|S-100 protein]]:** Sometimes positive (identifying the Schwann cell component).

### Complications and Malignant Transformation
While [[neurofibromas]] are inherently benign, there is a risk of malignant transformation, particularly in the setting of NF1. 
*   **Transformation Rate:** Approximately 3% of patients with von Recklinghausen disease develop a malignancy.
*   **Resulting Tumor:** The benign plexiform neurofibroma can undergo sarcomatous transformation into a Malignant peripheral nerve sheath tumor (MPNST).
*   **Characteristics of MPNST:** These are highly aggressive, poorly defined, infiltrative sarcomas composed of spindle cells with extreme nuclear pleomorphism, high mitotic activity, and multifocal tumor necrosis. 

### Differential Diagnosis: Neurofibroma vs. Schwannoma
It is crucial to distinguish a neurofibroma from a schwannoma (another common peripheral nerve sheath tumor).

| Feature | Neurofibroma | Schwannoma (Neurilemmoma) |
| :--- | :--- | :--- |
| **Location** | Dermis; along the nerve trunk | Cerebellopontine angle (vestibular branch of 8th nerve); extradural sites |
| **Number** | Solitary or multiple (in NF1) | Generally solitary |
| **Genetics** | Associated with NF1 (Chromosome 17) | Associated with NF2 (Chromosome 22) |
| **Gross Appearance** | Soft, well-demarcated but unencapsulated, mucoid cut surface | Firm, encapsulated, translucent/tan cut surface |
| **Microscopy** | Dense collagen, mucoid matrix, wavy nuclei, residual neurites present inside | Compact Antoni A areas (with Verocay bodies) and myxomatous Antoni B areas |
| **Infiltration** | May infiltrate the peripheral nerve | Encapsulated along the edge of the nerve without invading it |
| **Immunohistochemistry**| EMA positive, sometimes S-100 protein positive | Diffusely and strongly S-100 protein positive |
| **Behavior** | May undergo malignant transformation to MPNST | Invariably benign |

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
