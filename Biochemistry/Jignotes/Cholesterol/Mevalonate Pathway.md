---
status: pending
tags: []
subject: Biochemistry
topic: Cholesterol
up: 382
---
# Mevalonate Pathway

### Mevalonate Pathway (Cholesterol Biosynthesis)

The Mevalonate pathway is the crucial metabolic sequence responsible for the endogenous synthesis of cholesterol and other isoprenoids from Acetyl-CoA. 

#### Site and Requirements
*   **Tissue Site:** Occurs in virtually all nucleated cells, but primarily in the Liver, Intestine, [[Adrenal cortex]], and Reproductive tissues (ovaries and testes).
*   **Subcellular Location:** Enzymes are located in the [[Cytosol]] and the [[Cytoplasm and its organelles|Smooth Endoplasmic Reticulum]] (SER).
*   **Carbon Source:** All 27 carbon atoms of cholesterol are derived entirely from Acetyl-CoA.
*   **Energy and Reducing Equivalents:** Requires [[Adenosine Triphosphate|ATP]] and [[NADPH]] (the latter is provided by the [[Hexose Monophosphate Shunt]] or [[Energetics of HMP Shunt Pathway\|HMP Shunt]]).

> [!warning] Diagram Alert
> flowchart of the mevalonate pathway showing conversion from acetyl-CoA to cholesterol with key enzymes

---

### Stages of Cholesterol Biosynthesis

The biosynthesis of cholesterol through the Mevalonate pathway is classically divided into five major stages.

#### 1. Synthesis of HMG-CoA (6-Carbon)
*   Two molecules of Acetyl-CoA condense to form Acetoacetyl-CoA, catalyzed by the enzyme Thiolase.
*   A third molecule of Acetyl-CoA is added to produce 3-Hydroxy-3-methylglutaryl-CoA (HMG-CoA).
*   **Key Enzyme:** Cytosolic HMG-CoA synthase.
*   *Note:* The cytosolic HMG-CoA synthase is distinct from the mitochondrial isozyme, which is dedicated to [[Ketogenesis]] (formation of [[ketone bodies]]).

#### 2. Formation of Mevalonate (6-Carbon)
*   [[HMG-CoA reductase|HMG-CoA]] is reduced to Mevalonate in an irreversible reaction.
*   **Key Enzyme:** HMG-CoA reductase, an integral membrane protein of the Smooth Endoplasmic Reticulum.
*   **Significance:** This is the **rate-limiting, committed, and highly regulated step** of cholesterol biosynthesis.
*   This step utilizes 2 molecules of NADPH as the reducing agent.

#### 3. Production of Isoprenoid Units (5-Carbon)
*   Mevalonate is phosphorylated by ATP in three sequential steps and subsequently decarboxylated.
*   This yields a 5-carbon active isoprene unit: Isopentenyl pyrophosphate (IPP).
*   IPP undergoes isomerization to form its isomer, Dimethylallyl pyrophosphate (DPP).

#### 4. Synthesis of Squalene (30-Carbon)
Isoprenoid units undergo a series of condensation reactions:
*   IPP (5C) + DPP (5C) âž” Geranyl pyrophosphate (10C).
*   Geranyl pyrophosphate (10C) + IPP (5C) âž” Farnesyl pyrophosphate (15C).
*   Two molecules of Farnesyl pyrophosphate (15C) condense, releasing pyrophosphate, to yield the 30-carbon linear structure Squalene.
*   **Key Enzyme:** Squalene synthase (requires NADPH and [[Magnesium]]).

#### 5. Conversion of Squalene to Cholesterol (27-Carbon)
*   Squalene is hydroxylated and undergoes a complex cyclization reaction utilizing Oxygen and NADPH to form Lanosterol, the first cyclic steroid intermediate (30-carbon).
*   Lanosterol undergoes a series of approximately 19 reactions (involving the removal of 3 methyl groups, reduction of double bonds, and shift of a double bond) to ultimately form Cholesterol (27-carbon).

---

### Regulation of the Mevalonate Pathway

The entire pathway is stringently controlled at the rate-limiting enzyme, HMG-CoA reductase.

| Mechanism | Activators (Upregulation) | Inhibitors (Downregulation) |
| :--- | :--- | :--- |
| **Feedback Inhibition** | Depletion of intracellular Cholesterol | Excess intracellular Cholesterol and Mevalonate |
| **Covalent Modification** | Phosphoprotein phosphatase (dephosphorylates the enzyme to its active form) | AMP-activated protein kinase (AMPK) (phosphorylates the enzyme to an inactive form when ATP is low) |
| **Hormonal Regulation** | [[Insulin]] and [[Thyroxine]] | [[Glucagon]] and [[Glucocorticoids]] |
| **Gene Transcription** | Sterol Regulatory Element-Binding Protein-2 (SREBP-2) binds to the Sterol Regulatory Element (SRE) when cholesterol levels are low | High Cholesterol prevents SREBP-2 binding and accelerates enzyme degradation |
| **Pharmacological** | None | [[HMG-CoA Reductase Inhibitors\|Statins]] (e.g., [[Lovastatin]], [[Simvastatin]]) act as competitive inhibitors |

---

### Easy-to-Remember Mnemonics

**Mnemonic for the Intermediates of Cholesterol Synthesis:**
"**A**ll **H**ungry **M**onsters **I**ngest **S**ome **C**holesterol"
*   **A**cetyl-CoA
*   **H**MG-CoA
*   **M**evalonate
*   **I**soprenoid Units (IPP/DPP)
*   **S**qualene
*   **C**holesterol

**Mnemonic for Hormonal Regulation of HMG-CoA Reductase:**
"**I**nsulin puts the enzyme **IN** action (activates/dephosphorylates). **G**lucagon makes the enzyme **GONE** (inactivates/phosphorylates)."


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
