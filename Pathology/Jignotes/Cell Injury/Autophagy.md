---
status: pending
tags: []
subject: Pathology
topic: Cell Injury
up: 22
---

# Autophagy

### DEFINITION
Autophagy (literally meaning "self-eating") is a tightly regulated cellular process in which [[Lysosomes#Lysosomal Enzymes|lysosomal enzymes]] digest the cell's own structural components and organelles during times of stress. It primarily serves as an adaptive survival mechanism during states of severe nutrient deficiency, allowing the starved cell to live by recycling its own contents to provide nutrients and cellular energy.

### MECHANISM OF AUTOPHAGY
When a cell is subjected to severe cellular stress or nutrient deprivation, it initiates a process to salvage energy:
1. **Sequestration:** Intracellular organelles, [[Protein|proteins]], and [[Cell Membrane\|cell membranes]] are engulfed within a double-membrane bound vacuole known as an autophagosome.
2. **Fusion:** The autophagosome fuses with [[lysosomes]] to form an autophagolysosome.
3. **Degradation:** Lysosomal hydrolases degrade the enclosed cellular components.
4. **Recycling:** The degraded breakdown products (e.g., [[amino acids]], [[lipids]]) are recycled to synthesize essential cellular proteins and generate [[Adenosine Triphosphate|ATP]]. 

If the nutrient deficiency is prolonged and this adaptive mechanism fails to meet the metabolic demands, the cell eventually undergoes programmed cell death (autophagy-associated cell death).

> [!warning] Diagram Alert
> Flowchart illustrating the steps of autophagy: Initiation -> Autophagosome formation -> Fusion with lysosome -> Autophagolysosome -> Degradation and recycling of cellular components

### PATHOLOGICAL AND PHYSIOLOGICAL SIGNIFICANCE

The role of autophagy in human pathology is diverse and complex, impacting various systemic diseases.

#### 1. Role in Cancer (The "Double-Edged Sword")
Autophagy plays a highly complex, dual role in the development and progression of [[Tumors of Nasal Cavity#Malignant Tumors|malignant tumors]]:
*   **Tumor Suppression (Early Stage):** Several autophagy genes (such as **Beclin-1** and certain **Atg genes**) act as tumor suppressors. These genes are frequently deleted or mutated in many human cancers. Loss of these genes promotes [[genomic instability]] and allows cancer cells to grow without triggering autophagic cell death.
*   **Tumor Survival (Late Stage):** Once a malignant neoplasm has formed, the tumor cells may hijack the autophagy pathway to survive in hostile microenvironments. It protects [[Molecualr Basis of Cancer|cancer cells]] when they are deprived of nutrients or oxygen due to rapid growth, insufficient [[Waldeyer's ring#Blood Supply|blood supply]], or exposure to [[Chemotherapy of Multi-bacillary Leprosy|chemotherapy]] and [[radiation therapy]].

#### 2. Role in Neurodegenerative Disorders
Impaired autophagy provides a direct molecular link between [[lysosomal storage diseases]] and neurodegenerative disorders.
*   Failure of autophagic clearance leads to the secondary accumulation of autophagic substrates, specifically ubiquitinated and aggregate-prone polypeptides.
*   Pathologic accumulation of proteins such as **alpha-synuclein** (seen in [[Parkinson's disease]]) and **Huntingtin protein** (seen in [[Huntington's Disease|Huntington's chorea]]) occurs when the autophagic machinery is defective, leading to neuronal toxicity and [[cell death]].

#### 3. Role in Infectious Diseases
Autophagy is a critical component of the [[Listeriosis#Host Immune Response|host immune response]] against intracellular pathogens.
*   **Macrophage Activation:** Interferon-gamma (**IFN-γ**) produced by Th1 cells stimulates autophagy within infected [[macrophages]].
*   **Microbial Clearance:** This process sequesters and destroys damaged organelles and intracellular bacteria, playing a pivotal role in containing infections like **[[Mycobacterium tuberculosis]]**.

### SUMMARY OF AUTOPHAGY FUNCTIONS

| Disease/Condition | Role of Autophagy | Clinical Consequence |
| :--- | :--- | :--- |
| **Nutrient Starvation** | Clears damaged organelles, recycles nutrients | Promotes cellular survival; prevents immediate cell death. |
| **Cancer** | Double-edged sword: Tumor suppression vs. Tumor survival | Early loss promotes malignancy; later activation protects tumor cells from chemotherapy. |
| **Neurodegenerative diseases** | Defective clearance of misfolded proteins | Accumulation of toxic aggregates (e.g., Huntingtin protein, alpha-synuclein). |
| **[[Tuberculosis]]** | IFN-γ stimulated microbial degradation | Destruction of intracellular **Mycobacterium tuberculosis** within macrophages. |

*Mnemonic to remember the roles of Autophagy:* **SINC**
*   **S**urvival (Nutrient recycling)
*   **I**nfections (Clearing intracellular bacteria)
*   **N**eurodegeneration (Failure leads to protein aggregates)
*   **C**ancer (Double-edged sword)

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
