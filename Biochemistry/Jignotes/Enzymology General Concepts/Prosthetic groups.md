---
status: pending
tags: []
subject: Biochemistry
topic: Enzymology General Concepts
up: 97
---
### PROSTHETIC GROUPS

A **prosthetic group** is a non-protein organic molecule or an inorganic metal ion that is tightly, and often covalently, bound to an [[Enzyme|enzyme]] to assist in its catalytic function. It is a permanent and heavily integrated structural component of the enzyme.

#### The Holoenzyme Concept
Enzymes that require a non-protein part to function are called complex enzymes.
*   **Apoenzyme**: The inactive protein portion of the enzyme.
*   **Prosthetic group** (or [[Co-enzymes|Coenzyme]]/[[Co-factors|Cofactor]]): The non-protein portion.
*   **Holoenzyme**: The active, complete enzyme formed by the combination of the apoenzyme and the prosthetic group.

> [!warning] Diagram Alert
> Flowchart showing Apoenzyme + Prosthetic Group binding to form an active Holoenzyme complex

#### Key Characteristics
*   **Binding Affinity:** Unlike classical coenzymes (which act as transient carriers or co-substrates and associate loosely), prosthetic groups are tightly integrated into the enzyme's structure by strong covalent bonds or very strong non-covalent interactions.
*   **Permanence:** They remain permanently associated with the enzyme and return to their original, baseline state at the end of the catalytic reaction.
*   **Thermostability:** They are generally low-molecular-weight, heat-stable compounds, unlike the heat-labile protein apoenzyme.

#### Types and Examples of Prosthetic Groups
Prosthetic groups can be broadly categorized into organic molecules and inorganic metal ions.

**1. Organic Prosthetic Groups**
Often derived from [[vitamins]] (especially B-complex vitamins).
*   **Flavin Adenine Dinucleotide (FAD) & Flavin Mononucleotide (FMN):** Derived from [[Vitamin B2|Riboflavin]] (Vitamin B2). Tightly bound to Flavoproteins (e.g., Succinate dehydrogenase).
*   **[[Vitamin B7|Biotin]] (Vitamin B7):** Covalently linked via an amide bond to the epsilon-amino group of a lysine residue in carboxylase enzymes (e.g., [[Acetyl-CoA carboxylase]], Pyruvate carboxylase).
*   **[[Heme]]:** An iron-porphyrin ring complex found tightly bound in [[Cytochromes]] (Complex III and IV of the [[Electron Transport Chain]]), [[Catalase]], and [[Hydroperoxidases|Peroxidase]]. 
*   **Pyridoxal Phosphate (PLP):** Derived from [[Vitamin B6|Pyridoxine]] (Vitamin B6). Acts as a prosthetic group in Aminotransferases (Transaminases) and decarboxylases.

**2. Inorganic Prosthetic Groups (Metalloenzymes)**
When a metal ion is a tightly integrated prosthetic group, the enzyme is termed a **Metalloenzyme** (distinct from a metal-activated enzyme where the metal is only loosely required).
*   **[[Zinc]] ($Zn^{2+}$):** Present in Carbonic anhydrase, [[Alkaline phosphatase]], and Carboxypeptidase.
*   **[[Iron]] ($Fe^{2+}$ / $Fe^{3+}$):** Found in Cytochromes and Catalase.
*   **[[Copper]] ($Cu^{2+}$):** Found in Cytochrome c oxidase and Tyrosinase.
*   **[[Selenium]]**: Found in Glutathione peroxidase.

#### Comparison: Coenzymes, Cofactors, and Prosthetic Groups

| Feature | Coenzymes | Metal-Activated Enzymes (Loose Cofactors) | Prosthetic groups |
| :--- | :--- | :--- | :--- |
| **Chemical Nature** | Organic molecules | Inorganic metal ions | Organic molecules or metal ions |
| **Binding Affinity** | Loose, transient, non-covalent | Loose, acts as a facilitator | Tight, often permanent and covalent |
| **Role during Reaction** | Acts as a second substrate (co-substrate) | Facilitates substrate binding | Structural and catalytic; returns to original state |
| **Examples** | NAD+, NADP+, Coenzyme A | Calcium in [[Lipase]] | Heme, FAD, Zinc in Carbonic anhydrase |

**Mnemonic to remember Complex Enzyme Components:**
**"A PRO acts as a WHOLE"**
*   **A** = **Apoenzyme** (Protein part)
*   **PRO** = **Prosthetic group** (Non-protein part)
*   **WHOLE** = **Holoenzyme** (Active complex)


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
