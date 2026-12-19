---
status: pending
tags: []
subject: Physiology
topic: The Cell And Its Functions
up: 14
---

### Physical Structure of the Cell

The cell is the fundamental structural and functional unit of the living body. The physical structure of a typical eukaryotic cell is broadly divided into three primary components: the [[cell membrane]], the [[cytoplasm]] (along with its embedded organelles), and the [[nucleus]].

> [!warning] Diagram Alert
> schematic drawing of a typical eukaryotic cell showing the cell membrane nucleus and major intracellular organelles

#### 1. Cell Membrane (Plasma Membrane)
The cell membrane is a thin (7.5 to 10 nm), pliable, and elastic protective sheath that envelopes the cell and separates the [[Chemical acid-base buffer systems|intracellular fluid]] from the [[extracellular fluid]]. It functions as a highly selective semi-permeable barrier based on a fluid mosaic model. 

**Composition of the Cell Membrane:**
*   **[[Protein|Proteins]] (55%):** These are scattered throughout the membrane in a mosaic pattern. 
    *   *Integral (Transmembrane) Proteins:* Span the entire membrane and act as ion channels, carrier proteins, and surface receptors.
    *   *Peripheral Proteins:* Attached to the inner or outer surface, often acting as enzymes or intracellular signal mediators.
*   **[[Lipids]] (40%):** Primarily responsible for the structural integrity and fluidity of the membrane. 
    *   *Phospholipids:* The most abundant lipid, forming a bilayer that prevents water-soluble substances from freely crossing.
    *   *[[Cholesterol]]:* A critical lipid that regulates membrane fluidity and stability.
    *   *Glycolipids:* Lipids with carbohydrate side chains.
*   **[[Carbohydrates]] (5%):** Mostly attached to proteins (glycoproteins) or lipids (glycolipids) on the extracellular surface, forming a loose carbohydrate coat called the glycocalyx that functions in cell adhesion and recognition.

#### 2. Cytoplasm and Membranous Organelles
The cytoplasm is the fluid-filled space between the cell membrane and the nucleus, containing the cytosol and specialized functional structures called organelles.

*   **[[Mitochondria]]**
    *   Known as the "powerhouses" of the cell, they extract energy from nutrients to synthesize [[adenosine triphosphate]] (ATP) through oxidative phosphorylation.
    *   *Structure:* Composed of a double lipid bilayer. The inner membrane is highly folded into cristae to increase surface area for oxidative enzymes. The inner cavity contains the mitochondrial matrix, which holds enzymes for the tricarboxylic acid cycle (TCA cycle).
    *   *Genetics:* Mitochondria possess their own circular double-stranded [[mitochondrial DNA]] and are capable of self-replication. They follow maternal inheritance.

*   **[[Endoplasmic Reticulum]] (ER)**
    *   A network of anastomosing membranous tubules, vesicles, and flattened cisternae.
    *   **Rough Endoplasmic reticulum (RER):** Studded with [[ribosomes]] on its outer surface. It is the primary site for the translation and synthesis of membrane-associated and secretory proteins.
    *   **[[Cytoplasm and its organelles|Smooth Endoplasmic Reticulum]] (SER):** Lacks ribosomes. It functions in lipid synthesis (e.g., steroid hormones), storage of calcium ions (especially in skeletal muscle), and drug detoxification via cytochrome P450 enzymes in the liver.

*   **[[Golgi Apparatus]]**
    *   Composed of stacked, flattened membranous sacs (cisternae) and is structurally and functionally linked to the ER.
    *   Functions as the cell's "packaging center," where proteins and lipids from the ER are modified, sorted, and packaged into secretory vesicles or lysosomes.

*   **[[Lysosomes]]**
    *   Referred to as the "recycle bin" or "suicidal bags" of the cell. 
    *   These are vesicular organelles containing potent acid hydrolases that function optimally at an acidic pH (pH ~5).
    *   They digest foreign organisms via [[Phagocytosis|phagocytosis]] and degrade damaged intracellular components via [[autophagy]].

*   **[[Peroxisomes]] (Microbodies)**
    *   Similar to lysosomes but contain [[oxidases]] instead of hydrolases.
    *   A key enzyme, [[catalase]], degrades highly reactive [[Hydrogen Peroxide as Disinfectant|hydrogen peroxide]] generated during cellular metabolism.
    *   They are critical for the oxidation of [[very long chain fatty acids]] (VLCFAs) and detoxification processes, such as breaking down alcohol in the liver.

#### 3. Non-Membranous Organelles and the Cytoskeleton
The [[cytoskeleton]] provides a mechanical matrix that determines cell shape, facilitates intracellular transport, and enables cellular movement. 

*   **[[Microtubules]]:** The largest cytoskeletal filaments, made of tubulin. They form the mitotic spindle during cell division, provide tracks for molecular motors (such as kinesin for anterograde transport and dynein for retrograde transport), and form the core of motile structures like cilia and sperm flagella.
*   **[[Microfilaments]]:** The thinnest filaments, primarily made of [[actin]]. They are essential for cellular motility (e.g., pseudopodia, phagocytosis) and the sliding filament mechanism in muscle contraction.
*   **[[Intermediate Filaments]]:** Provide mechanical stability and are highly tissue-specific, making them excellent tumor markers.

**Table: Tissue-Specific Intermediate Filaments**

| Filament Type | Tissue / Cell Type | Clinical Significance / Tumor Marker |
| :--- | :--- | :--- |
| **[[Clinical Aspects of Neoplasia\|Vimentin]]** | Connective tissue (Fibroblasts) | Mesenchymal tumors / Sarcomas |
| **Desmin** | Muscle tissue | Rhabdomyosarcoma |
| **Keratin** | Epithelial cells | Squamous cell carcinoma |
| **Glial fibrillary acidic protein (GFAP)** | Astrocytes (Glial cells) | Astrocytoma / Glioblastoma |
| **Nuclear Lamin** | Nucleus of all cells | Progeria (Premature aging syndrome) |

> **Mnemonic:** To remember the intermediate filaments and their origins, think **"Very Deep Glial Knowledge Lingers"** 
> * **V**imentin (Connective tissue)
> * **D**esmin (Muscle)
> * **G**FAP (Astrocytes/Glia)
> * **K**eratin (Epithelium)
> * **L**amin (Nucleus)

#### 4. The Nucleus
The nucleus is the control center of the cell and houses the genetic blueprint required for cell function and reproduction.
*   **Nuclear Envelope:** A double-membrane structure surrounding the nucleus. It contains highly organized nuclear pore complexes that regulate the entry and exit of molecules (e.g., importins move substances in; exportins move substances out).
*   **Chromatin:** The complex of [[DNA]] and structural proteins called [[histones]]. The basic repeating structural unit of chromatin is the [[nucleosome]]. During cell division, chromatin tightly condenses into visible [[chromosomes]].
*   **Nucleolus:** A dense, non-membranous structure within the nucleus responsible for the transcription and assembly of [[Transcription|ribosomal RNA]] (rRNA).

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
