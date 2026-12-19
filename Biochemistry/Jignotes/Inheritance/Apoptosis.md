---
status: pending
tags: []
subject: Biochemistry
topic: Inheritance
up: 771
---

# Apoptosis

### Apoptosis (Programmed Cell Death)

Apoptosis is derived from the Greek word for "falling leaves," indicating a natural, internally programmed cellular event. It refers to programmed cell death or cell suicide, which is a highly regulated biochemical process used to eliminate superfluous, aged, or partially damaged cells. Unlike [[Tissue Necrosis\|necrosis]], apoptosis occurs without the loss of cell contents into the surrounding medium and does not induce an [[Termination of Acute Inflammatory Response|inflammatory response]] or an immunological response.

#### Biological Functions of Apoptosis
Apoptosis is essential for organismal homeostasis and development:
*   **Embryogenesis and Development:** Shapes organs and tissues, such as the precise removal of cells between developing finger bones to carve individual digits.
*   **Immune System Regulation:** Eliminates immunoresponsive [[T Cells\|T-cells]] and [[B Lymphocytes|B-cells]] at the end of an infection. Crucially, it destroys developing cells in the thymus gland that produce anti-self antibodies, preventing [[autoimmune diseases]].
*   **Physiologic Cell Turnover:** Responsible for the monthly sloughing of cells of the uterine wall during [[menstruation]].
*   **Protection against Abnormal Cells:** Triggers cell suicide in response to severe stresses (DNA damage, heat, hyperosmolarity, UV light, gamma irradiation) or viral infections, preventing the replication of potentially mutated or infected cells.

#### Morphological and Biochemical Features
The structural changes that occur during apoptosis are distinct and highly coordinated:
1.  **Nuclear and Cellular Shrinkage:** The cell and nucleus visibly shrink.
2.  **Chromatin Condensation:** The nuclear chromatin condenses.
3.  **Membrane Blebbing:** The [[plasma membrane]] becomes blebbed and alters its surface properties.
4.  **DNA Fragmentation:** Endonucleases are activated and degrade the chromosomal DNA into nucleosome-size fragments (approximately 170 base pairs), producing a characteristic "step-ladder pattern" on DNA electrophoresis.
5.  **Formation of Apoptotic Bodies:** The cell sheds membranous particles (apoptotic bodies) that encapsulate the intracellular content.
6.  **Phagocytosis:** The remnants are rapidly engulfed and digested by [[macrophages]] and other phagocytic cells.

> **Mnemonic:** To remember the cellular changes in apoptosis, think of the word **SCAB**:
> **S**hrinkage of cell
> **C**hromatin condensation
> **A**poptotic bodies formation
> **B**lebbing of plasma membrane

> [!warning] Diagram Alert
> morphological steps of apoptosis compared to necrosis

#### Molecular Pathways of Apoptosis
The execution of apoptosis relies on the activation of a cascade of cytoplasmic proteases known as caspases (cysteinyl aspartate-specific proteases). Caspases hydrolyze specific peptide bonds on the carboxyl-terminal side of an aspartate residue. 

There are two major pathways that activate the caspase cascade:

##### 1. Extrinsic Pathway (Death Receptor Pathway)
*   Initiated by external signals, such as Tumor necrosis factor (TNF-alpha) or Fas ligand, binding to specific death receptors (e.g., Fas receptor, TNFR) on the plasma membrane.
*   The occupied receptors interact with cytosolic adapter proteins (such as FADD and TRADD).
*   These complexes recruit and activate **procaspase 8** to form active **caspase 8**, triggering the execution phase of cell death.

##### 2. Intrinsic Pathway (Mitochondrial Pathway)
*   Initiated by intrinsic cellular stresses, such as DNA damage, loss of cell contacts, or lack of growth factors.
*   An increase in calcium concentration, [[oxidative stress]], or other stimuli causes mitochondrial membrane permeabilization (MMP) through the opening of the mitochondrial permeability transition pore (MPTP).
*   This permeabilization results in the release of **[[cytochrome c]]** from the [[mitochondria]] into the [[cytosol]].
*   Cytochrome c combines with other pro-apoptotic factors to form a complex known as the **apoptosome**.
*   The apoptosome activates initiator caspases, which subsequently activate effector caspases (like **caspase 3**), ultimately leading to cell death.

> [!warning] Diagram Alert
> extrinsic and intrinsic pathways of apoptosis showing the caspase cascade

#### Regulation of Apoptosis
Apoptosis is tightly controlled by a network of interacting genes and proteins:
*   **Pro-apoptotic (Oncosuppressor) Genes:** 
    *   *p53 gene*: Halts the cell cycle to allow for DNA repair; if damage is irreparable, it induces apoptosis by increasing the expression of a Cdk inhibitor.
    *   *c-fos* and *Rb*.
    *   *Bax* and *Bak* promote outer mitochondrial membrane permeabilization.
*   **Anti-apoptotic (Survival) Genes:**
    *   *Bcl-2* and related proteins protect the cell from apoptosis by maintaining mitochondrial integrity.

#### Comparison: Apoptosis vs. Necrosis

| Feature | Apoptosis | Necrosis |
| :--- | :--- | :--- |
| **Nature of Death** | Programmed cell suicide (Physiologic or Pathologic) | Unregulated cell death due to severe injury (Pathologic) |
| **Stimulus** | Specific internal or external signals (e.g., DNA damage, developmental cues) | Severe hypoxia, toxins, extreme heat, trauma, |
| **Membrane Integrity** | Maintained initially; forms apoptotic bodies | Lost early; cells swell and plasma membrane ruptures, |
| **Inflammatory Response** | Absent (cells quickly phagocytosed) | Present (intracellular contents spill, causing inflammation), |
| **Biochemical Hallmark** | Caspase cascade activation, orderly DNA fragmentation | Non-specific degradation by various hydrolytic enzymes |

#### Clinical Correlations of Apoptosis

*   **Cancer:** Malignant cells often acquire resistance to apoptosis, allowing them to achieve cellular immortality. Mutations inactivating the *p53 gene* or overexpressing the anti-apoptotic *Bcl-2* gene are common mechanisms by which tumors evade programmed cell death.
*   **Autoimmune Diseases:** Failure of the apoptosis mechanism to properly eliminate auto-reactive T-cells and B-cells can lead to disorders where the immune system attacks host tissues.
*   **Neurodegenerative Disorders:** Conversely, excessive or inappropriate apoptosis is a central feature in chronic neurologic diseases, such as **[[Alzheimer's Disease|Alzheimer disease]]** and **[[Parkinson's Disease|Parkinson disease]]**, leading to the progressive loss of functional neurons.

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
