---
status: pending
tags: []
subject: Anatomy
topic: Neuroanatomy
up: 934
---
# Neural Crest Cells

### Origin and Formation
During the process of [[Neurulation]], the neuroectoderm overlying the notochord thickens to form the neural plate. As the lateral edges of the neural plate elevate to form the neural folds, a specialized group of cells develops at the junction between the neuroectoderm and the overlying surface ectoderm. 

*   These specialized cells are the **neural crest cells** (NCCs).
*   When the neural folds fuse to form the neural tube, the neural crest cells detach from the surface ectoderm and the neural tube.
*   They initially position themselves on the dorsolateral aspect of the neural tube.
*   Subsequently, they undergo an epithelial-to-mesenchymal transition, becoming highly motile, and migrate extensively to distant sites throughout the developing embryo to form a vast array of structures.

> [!warning] Diagram Alert
> Formation and migration of neural crest cells from the neural tube

### Derivatives of Neural Crest Cells
Neural crest cells are incredibly versatile and differentiate into diverse cell types across multiple organ systems. Their derivatives can be broadly categorized into nervous system and non-nervous system structures.

#### 1. Peripheral Nervous System (PNS)
Neural crest cells are the primary source of the [[Peripheral nervous system]].
*   **Sensory Ganglia:** Form the neurons of the dorsal root ganglia (spinal ganglia) and the sensory ganglia of cranial nerves (V, VII, IX, X).
*   **Autonomic Ganglia:** Give rise to postganglionic sympathetic and parasympathetic neurons.
*   **Enteric Nervous System:** Form the entire enteric nerve plexus governing the gastrointestinal tract.
*   **Supportive Cells:** Differentiate into Schwann cells (which provide myelin and neurilemmal sheaths for peripheral nerve fibers) and satellite cells of the peripheral ganglia.

#### 2. Endocrine and Paracrine Glands
*   **Adrenal Gland:** Form the Chromaffin cells of the adrenal medulla.
*   **Thyroid Gland:** Differentiate into the Parafollicular cells (C cells) that secrete calcitonin.

#### 3. Head, Neck, and Facial Structures
Unlike the rest of the body where mesoderm forms the connective tissue, in the head and neck, neural crest cells act as *ectomesenchyme* and form major structural components:
*   **Skeletal Elements:** Bones of the face and part of the cranial vault (frontal, parietal, squamous temporal, maxilla, zygomatic, nasal, vomer, palatine, and mandible).
*   **Teeth:** Form odontoblasts, which are responsible for producing tooth dentine.
*   **[[Pharyngeal arches]]:** Form the cartilaginous derivatives of the pharyngeal arches.
*   **Soft Tissues:** Contribute to the dermis, smooth muscle, and adipose tissue of the face and the ventral aspect of the neck.

#### 4. Ocular (Eye) Structures
*   **Muscles:** Form the smooth muscles of the ciliary body.
*   **Connective Tissue:** Contribute to the sclera and the choroid.
*   **Cornea:** Form the substantia propria and the posterior epithelium of the cornea.

#### 5. Cardiovascular System
*   **Septation:** Crucial for the formation of the conotruncal septum (aorticopulmonary septum), which divides the truncus arteriosus into the ascending aorta and pulmonary trunk.
*   **Valves:** Contribute to the formation of the cardiac semilunar valves.

#### 6. Integumentary and Meningeal Structures
*   **Pigmentation:** Form melanoblasts, which migrate into the epidermis and hair follicles to become melanin-producing melanocytes.
*   **Meninges:** Differentiate into the leptomeninges (the pia mater and the arachnoid mater) covering the brain and spinal cord.

### Summary Table of Derivatives

| System / Category | specific Structures Derived from Neural Crest Cells |
| :--- | :--- |
| **Nervous System** | Dorsal root ganglia, Cranial nerve sensory ganglia (V, VII, IX, X), Sympathetic & Parasympathetic ganglia, Enteric plexus, Schwann cells, Satellite cells |
| **Endocrine System** | Adrenal medulla (Chromaffin cells), Parafollicular (C) cells of the thyroid |
| **Skeletal & Dental** | Facial and vault bones (mandible, maxilla, frontal, etc.), Pharyngeal arch cartilages, Odontoblasts (dentine) |
| **Cardiovascular** | Conotruncal (aorticopulmonary) septum, Cardiac semilunar valves |
| **Eye** | Ciliary muscles, Choroid, Sclera, Corneal stroma and endothelium |
| **Other Tissues** | Melanocytes (skin pigmentation), Pia mater, Arachnoid mater, Dermis/fat of the face and neck |

### Mnemonic for Neural Crest Derivatives
To easily remember the major derivatives of neural crest cells, use the mnemonic **"GAMES OF CAPS"**:

*   **G**anglia (Dorsal root, Cranial sensory, Autonomic)
*   **A**drenal medulla (Chromaffin cells)
*   **M**elanocytes
*   **E**nteric nervous system plexus
*   **S**chwann cells (and satellite cells)
*   **O**dontoblasts (tooth dentine)
*   **F**acial bones & Connective tissue
*   **C**onotruncal septum (heart)
*   **A**rachnoid and Pia mater (leptomeninges)
*   **P**arafollicular cells (C-cells of the thyroid)
*   **S**emilunar valves of the heart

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
