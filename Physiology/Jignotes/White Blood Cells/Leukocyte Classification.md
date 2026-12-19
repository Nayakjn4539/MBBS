---
status: pending
tags: []
subject: Physiology
topic: White Blood Cells
up: 477
---

# Leukocyte Classification

White blood cells (WBCs), or [[Functions of Blood|leukocytes]], are the mobile units of the body's protective system. The normal total leukocyte count in an adult ranges from 4,000 to 11,000 cells/µL. 

Leukocytes are broadly classified into two main categories based on the presence or absence of prominent specific granules in their cytoplasm and the shape of their nucleus.

> [!warning] Diagram Alert
> classification flowchart of white blood cells showing the lineage of granulocytes and agranulocytes from stem cells

#### 1. Granulocytes (Polymorphonuclear Leukocytes)
These cells contain prominent cytoplasmic granules and have multilobed nuclei. They are produced in the bone marrow.
*   **[[Leukocyte Classification#Neutrophils|Neutrophils]]**
*   **[[Eosinophil Structure and Function|Eosinophils]]**
*   **[[Basophils]]**

#### 2. Agranulocytes (Mononuclear Leukocytes)
These cells lack specific coarse cytoplasmic granules (though they may have fine non-specific azurophilic granules) and possess a single, non-lobated nucleus. 
*   **[[Lymphocytes]]**
*   **[[Monocytes]]**

---

### Differential Leukocyte Count and Mnemonic

To remember the relative abundance of each type of leukocyte in a normal peripheral blood smear, use the following easy-to-remember mnemonic:

> **Mnemonic: N**ever **L**et **M**onkeys **E**at **B**ananas 
> *(In decreasing order of normal percentage)*
> *   **N**eutrophils: 50–70%
> *   **L**ymphocytes: 20–40%
> *   **M**onocytes: 2–8%
> *   **E**osinophils: 1–4%
> *   **B**asophils: 0–1% (approx. 0.4%)

---

### Detailed Characteristics of Leukocyte Types

#### Neutrophils
*   **Morphology:** They have a diameter of 10–15 µm. The nucleus is multi-lobed (typically 2 to 5 lobes) connected by thin chromatin strands. The cytoplasm contains fine, pale pink/purple granules.
*   **Function:** They are highly amoeboid and perform active [[Phagocytosis|phagocytosis]]. 
*   **Clinical Significance:** They serve as the **first line of defense** against acute bacterial and pyogenic infections. An increase in their number is called neutrophilia, which is a hallmark of acute inflammation.

#### Eosinophils
*   **Morphology:** Similar in size to neutrophils, but the nucleus is typically bilobed (spectacle-shaped). Their most defining feature is the presence of coarse, brick-red, acidophilic granules that often crowd the cytoplasm.
*   **Secretions:** The granules contain toxic chemicals such as major basic protein, eosinophil cationic protein, and eosinophil-derived neurotoxin.
*   **Function:** They are primary defenders against parasitic infections (helminths) and play a critical role in moderating allergic reactions (e.g., [[bronchial asthma]]).

#### Basophils
*   **Morphology:** They contain large, coarse, deeply basophilic (purple-blue) granules that frequently obscure the underlying unsegmented or bilobed nucleus. 
*   **Secretions:** Their granules are rich in [[histamine]], [[heparin]], and [[leukotrienes]]. 
*   **Function:** Closely related to tissue mast cells, basophils are pivotal in initiating and mediating allergic and anaphylactic reactions. Heparin helps prevent blood clotting.

#### Lymphocytes
*   **Morphology:** They vary in size (small: 7–10 µm; large: 10–15 µm). They feature a large, dense, round nucleus that occupies most of the cell, leaving only a thin rim of pale blue, agranular cytoplasm.
*   **Classification by Function:**
    *   **[[B lymphocytes]] (B cells):** Responsible for [[humoral immunity]] (antibody-mediated immunity); they transform into plasma cells that secrete [[antibodies]].
    *   **[[T lymphocytes]] (T cells):** Responsible for [[Cell Mediated Immunity#Cell-Mediated Immunity|cell-mediated immunity]].
    *   **[[Natural killer cells]] (NK cells):** Mediate natural and non-specific immunity against tumors and virus-infected cells.
*   **Clinical Significance:** They are the primary cells governing the adaptive immune response. An increase (lymphocytosis) is commonly seen in viral infections.

#### Monocytes
*   **Morphology:** The largest of the leukocytes in peripheral blood (12–25 µm in diameter). They have an eccentric, kidney-shaped or horseshoe-shaped nucleus. The cytoplasm is abundant, turbid, and "ground glass" in appearance.
*   **Function:** They are actively phagocytic. Upon migrating from the blood into the tissues, they enlarge and transform into [[tissue macrophages]] (e.g., [[Kupffer cells]] in the liver, microglia in the brain). 
*   **Clinical Significance:** Together with tissue macrophages, they form the [[mononuclear phagocyte system]]. They act as the **second line of defense** and are especially important in fighting chronic infections (like tuberculosis) and clearing cellular debris.

---

### Summary Table of Leukocyte Features

| Leukocyte | Category | Normal Percentage | Key Morphological Feature | Primary Function |
| :--- | :--- | :--- | :--- | :--- |
| **Neutrophils** | Granulocyte | 50–70% | Multilobed nucleus; fine pale granules | First line of defense; acute bacterial phagocytosis |
| **Eosinophils** | Granulocyte | 1–4% | Bilobed nucleus; coarse brick-red granules | Defense against parasitic infections and allergy regulation |
| **Basophils** | Granulocyte | 0–1% | Large, dark blue granules obscuring the nucleus | Release of histamine and heparin; mediates allergic reactions |
| **Lymphocytes** | Agranulocyte | 20–40% | Large round nucleus; scanty clear cytoplasm | Humoral immunity and cell-mediated immunity |
| **Monocytes** | Agranulocyte | 2–8% | Kidney-shaped nucleus; abundant "ground glass" cytoplasm | Transforms into [[macrophages]]; chronic infection defense |

> [!warning] Diagram Alert
> detailed illustrations comparing the morphology, nucleus shape, and cytoplasmic granulation of the five leukocyte types side-by-side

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
