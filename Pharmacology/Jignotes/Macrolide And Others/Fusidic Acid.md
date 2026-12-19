---
status: pending
tags: []
subject: Pharmacology
topic: Macrolide And Others
up: 1004
---

# Fusidic Acid

*Please note that the following information regarding Fusidic acid relies on external medical knowledge, as this specific drug is absent from the provided reference documents, and you may want to independently verify this information.*

### **Overview of Fusidic Acid**
Fusidic acid (often formulated as sodium fusidate) is a narrow-spectrum, bacteriostatic antibiotic originally derived from the fungus *Fusidium coccineum*. While it is often studied alongside macrolides and lincosamides because it acts as a protein synthesis inhibitor, structurally it belongs to the fusidanes class. It has a steroid-like chemical structure but completely lacks corticosteroid activity.

### **Mechanism of Action**
Fusidic acid inhibits bacterial protein synthesis by interfering with the translocation step during mRNA translation. 
1. It irreversibly binds to elongation factor G (EF-G) and the bacterial ribosome.
2. This binding prevents the release of EF-G from the ribosome after GTP hydrolysis.
3. Because EF-G remains stuck to the ribosome, further addition of [[amino acids]] to the growing peptide chain is halted.

> [!warning] Diagram Alert
> flowchart showing the bacterial ribosome with mrna and elongation factor g being physically blocked from detachment by fusidic acid leading to protein synthesis arrest

### **Antimicrobial Spectrum**
Its spectrum of activity is notably narrow and specifically targets Gram-positive organisms:
*   **Highly Active:** [[Staphylococcus aureus]] (including methicillin-resistant Staphylococcus aureus or [[Staphylococcal infections|MRSA]]) and coagulase-negative staphylococci (e.g., Staphylococcus epidermidis).
*   **Moderately Active:** Corynebacterium species and most Clostridium species.
*   **Inactive:** Most Gram-negative bacteria and enterococci are naturally resistant due to poor penetration of the drug through the outer membrane.

### **Pharmacokinetics (ADME)**
*   **Absorption:** Well absorbed from the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]].
*   **Distribution:** Highly lipid-soluble with excellent tissue penetration. It achieves high concentrations in bone tissue, synovial fluid, and deep-seated [[abscesses]], making it uniquely valuable for orthopedic infections. It is highly bound to [[plasma proteins]] (>95%).
*   **Metabolism & Excretion:** Extensively metabolized in the liver and excreted almost entirely in the [[bile]] and feces. Renal excretion is negligible, so dose adjustments are generally not required in [[Acute renal failure|renal failure]].

### **Clinical Indications**
| Route of Administration | Typical Indications | Clinical Notes |
| :--- | :--- | :--- |
| **Topical (Cream/Ointment)** | [[Impetigo]], infected [[Atopic Dermatitis\|dermatitis]], [[folliculitis]], superficial wound infections | Widely used for localized Staphylococcal skin infections. |
| **Topical (Eye Drops)** | Bacterial conjunctivitis | Formulated as a viscous liquid that provides long contact time with the conjunctiva. |
| **Systemic (Oral/IV)** | [[Infections Of Bone\|Osteomyelitis]], [[septic arthritis]], staphylococcal endocarditis, abscesses | **Always used in combination** (e.g., with [[rifampicin]] or flucloxacillin) for systemic infections to prevent rapid emergence of [[drug resistance]]. |

### **Adverse Effects**
*   **Gastrointestinal:** Nausea, vomiting, and dyspepsia are the most common side effects with oral use.
*   **Hepatic:** Reversible [[Alcohol Toxicity|hepatotoxicity]] characterized by [[Hereditary Hyperbillirubinemia|hyperbilirubinemia]] and elevated hepatic transaminases (especially seen with high-dose intravenous therapy).
*   **Vascular:** Intravenous administration can cause severe [[thrombophlebitis]] and venospasm; it must be administered via a slow infusion into a large vein.
*   **Dermatological:** Mild local irritation or [[Acute Eczematous Dermatitis|contact dermatitis]] with topical preparations.

### **Drug Interactions**
*   **Statin Interaction:** Fusidic acid is an inhibitor of [[cytochrome P450]] enzymes, particularly **CYP3A4**. Concurrent use with statins (e.g., [[simvastatin]], [[atorvastatin]]) severely increases blood statin levels, drastically elevating the risk of life-threatening [[rhabdomyolysis]]. Systemic fusidic acid is contraindicated in patients taking statins.

### **Mechanism of Resistance**
Resistance develops very rapidly if fusidic acid is used as monotherapy for systemic infections.
*   **Chromosomal Mutations:** Mutations in the *fusA* gene alter the structure of elongation factor G, preventing the drug from binding.
*   **Plasmid-Mediated:** Acquisition of *fusB* or *fusC* genes, which produce proteins that bind to EF-G and rescue it from fusidic acid inhibition.

### **Mnemonic**
Remember the key features of this drug with the mnemonic **FUSIDIC**:
*   **F** - **F**or Staphylococcus aureus (especially MRSA)
*   **U** - **U**nique mechanism (binds Elongation factor G)
*   **S** - **S**kin infections (topical) & **S**ystemic bone infections
*   **I** - **I**cterus / [[Jaundice]] (causes reversible hepatotoxicity)
*   **D** - **D**on't use alone systemically (combine with rifampicin to prevent resistance)
*   **I** - **I**nteracts heavily with statins (risk of rhabdomyolysis)
*   **C** - **C**onjunctivitis (effective as eye drops)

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
