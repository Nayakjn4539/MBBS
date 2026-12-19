---
status: pending
tags: []
subject: Biochemistry
topic: Cholesterol
up: 381
---
# Cholesterol Synthesis

### Core Characteristics of Cholesterol Biosynthesis
*   **Precursor:** All 27 carbon atoms of Cholesterol are derived entirely from Acetyl-CoA.
*   **Reducing Equivalents:** Requires [[NADPH]] (primarily provided by the [[Energetics of HMP Shunt Pathway|HMP shunt pathway]]).
*   **Energy Source:** The process is highly energy-dependent, requiring [[Adenosine Triphosphate|ATP]] and the hydrolysis of high-energy thioester bonds.
*   **Subcellular Location:** Reactions occur partially in the [[Cytoplasm]] and partly in the [[Cytoplasm and its organelles|Smooth Endoplasmic Reticulum]] (SER).
*   **Primary Tissue Sites:** While almost all nucleated cells can synthesize Cholesterol, the major sites are the Liver (accounts for ~50%), Intestine (~15%), [[Adrenal cortex]], Testes, [[Ovaries]], and Skin.

> [!warning] Diagram Alert
> Flowchart showing the major cellular compartments involved in cholesterol biosynthesis, specifically highlighting the transition of substrates between the cytoplasm and the smooth endoplasmic reticulum

---

### Stages of Cholesterol Synthesis
The biosynthesis of Cholesterol involves over 30 enzymatic steps, broadly categorized into five major stages:

#### Stage 1: Synthesis of HMG-CoA (6C)
1. Two molecules of Acetyl-CoA (2C) condense to form Acetoacetyl-CoA (4C), catalyzed by the enzyme Thiolase.
2. A third molecule of Acetyl-CoA is added to form [[HMG-CoA reductase|HMG-CoA]] (3-hydroxy-3-methylglutaryl-CoA, 6C). 
   *   *Enzyme:* Cytosolic HMG-CoA synthase.
   *   *Note:* The cytosolic enzyme is specific for Cholesterol synthesis, while the mitochondrial counterpart is used for the synthesis of [[Ketone bodies]].

#### Stage 2: Formation of Mevalonate (6C)
*   HMG-CoA is reduced to Mevalonate (6C) by consuming two molecules of NADPH.
*   *Enzyme:* HMG-CoA reductase (An integral membrane protein of the Smooth Endoplasmic Reticulum).
*   *Significance:* This is the **rate-limiting step** and the major committed step of the entire biosynthetic pathway.

#### Stage 3: Production of Isoprenoid Units (5C)
*   Mevalonate undergoes three successive phosphorylations using ATP, followed by a decarboxylation reaction.
*   This forms the 5-carbon active Isoprenoid units: Isopentenyl pyrophosphate (IPP) and its isomer Dimethylallyl pyrophosphate (DPP).

#### Stage 4: Synthesis of Squalene (30C)
1. Condensation of IPP (5C) and DPP (5C) generates Geranyl pyrophosphate (10C).
2. Addition of another IPP (5C) produces Farnesyl pyrophosphate (15C).
3. Two molecules of Farnesyl pyrophosphate (15C) condense and are reduced using NADPH to form the 30-carbon linear molecule Squalene.
   *   *Enzyme:* Squalene synthase.

#### Stage 5: Conversion of Squalene to Cholesterol (27C)
1. Squalene undergoes epoxidation (requires Molecular oxygen and NADPH) and subsequent cyclization to form Lanosterol.
   *   *Enzyme:* Oxidosqualene cyclase (or Lanosterol cyclase).
   *   *Significance:* Lanosterol is the first cyclic Sterol formed in the pathway.
2. Lanosterol (30C) undergoes a complex 19-step reaction sequence, involving the removal of three methyl groups, double bond migration, and reduction of side chains, finally yielding Cholesterol (27C).
   *   *Key Intermediates:* Zymosterol, Desmosterol, and 7-Dehydrocholesterol.

> **Mnemonic for the major intermediates of Cholesterol Synthesis:**
> **A**ll **H**airy **M**en **I**magine **S**ome **L**adies **C**ry
> **A**cetyl-CoA â†’ **H**MG-CoA â†’ **M**evalonate â†’ **I**soprenoid units â†’ **S**qualene â†’ **L**anosterol â†’ **C**holesterol

---

### Regulation of Cholesterol Synthesis
The maintenance of cholesterol homeostasis is tightly regulated, primarily targeting the enzyme HMG-CoA reductase.

#### 1. Transcriptional Regulation (SREBP Pathway)
This is the primary mechanism for long-term regulation based on intracellular Cholesterol levels.
*   **Low Cholesterol State:** A transcription factor called SREBP-2 (Sterol Regulatory Element Binding Protein) binds to SCAP (SREBP Cleavage-Activating Protein) in the [[Endoplasmic Reticulum]]. When cholesterol is low, the SCAP-SREBP complex moves to the [[Golgi apparatus]], where proteases cleave and release the active regulatory domain of SREBP-2. This domain enters the [[Nucleus]] and binds to the Sterol Regulatory Element (SRE), upregulating the transcription of the HMG-CoA reductase and [[High Density Lipoprotein|LDL receptor]] genes.
*   **High Cholesterol State:** Cholesterol and Oxysterol bind to SCAP and Insig (Insulin-induced gene protein). This interaction anchors the SCAP-SREBP complex securely in the Endoplasmic Reticulum, preventing its activation. Gene transcription of cholesterol-synthesizing enzymes plummets.

> [!warning] Diagram Alert
> Flowchart of the SREBP pathway demonstrating how high and low intracellular cholesterol levels dictate the movement of SCAP SREBP from the endoplasmic reticulum to the golgi and nucleus

#### 2. Covalent Modification (Phosphorylation/Dephosphorylation)
Short-term, rapid regulation is managed by modifying the enzyme's phosphorylation state.
*   **Inactivation:** AMP-activated protein kinase (AMPK) phosphorylates HMG-CoA reductase, rendering it **inactive**. This occurs during low energy states (high AMP/ATP ratio) or due to specific hormonal cues.
*   **Activation:** A Phosphoprotein phosphatase removes the phosphate group, rendering the enzyme **active**.

#### 3. Hormonal Regulation
| Hormone | Effect on Cholesterol Synthesis | Mechanism |
| :--- | :--- | :--- |
| **[[Insulin]]** | Upregulates (Activates) | Promotes dephosphorylation of HMG-CoA reductase (active form) and increases its gene expression. |
| **[[Thyroxine]]** | Upregulates (Activates) | Stimulates the expression and activity of HMG-CoA reductase. |
| **[[Glucagon]]** | Downregulates (Inhibits) | Promotes phosphorylation via [[Adenylyl Cyclase-cAMP System\|cAMP]] pathways, rendering the enzyme inactive. |
| **[[Glucocorticoids]]** | Downregulates (Inhibits) | Decreases the activity and transcription of HMG-CoA reductase. |

#### 4. Allosteric / Feedback Inhibition
*   The end product, Cholesterol, as well as the immediate product, Mevalonate, exert direct feedback inhibition on HMG-CoA reductase.
*   High intracellular cholesterol also triggers the proteolytic degradation of the HMG-CoA reductase enzyme itself (facilitated by ubiquitin-proteasome targeting via Insig).

#### 5. Pharmacological Inhibition
*   **[[HMG-CoA Reductase Inhibitors|Statins]]** (e.g., Lovastatin, Atorvastatin, Simvastatin) are structural analogs of HMG-CoA.
*   They act as **reversible, competitive inhibitors** of HMG-CoA reductase. 
*   By inhibiting de novo synthesis, statins decrease intracellular cholesterol, which secondarily upregulates the expression of the LDL receptor, promoting the clearance of LDL-Cholesterol from the bloodstream.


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
