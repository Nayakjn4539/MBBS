---
status: pending
tags: []
subject: Microbiology
topic: Immunology
up: 329
---

# Acute Phase reactant proteins

### Definition and Origin

Acute Phase Reactant Proteins (APRs) are a specialized group of serum proteins whose concentrations either increase or decrease exponentially in response to acute inflammatory conditions. 

*   **Primary Site of Synthesis:** They are predominantly synthesized by the liver at a steady baseline concentration.
*   **Alternative Sites of Synthesis:** During inflammation, production is also upregulated in [[Mechanisms maintining Fluidity of Blood|endothelial cells]], [[Scleroderma|fibroblasts]], [[monocytes]], and adipocytes.

**Mnemonic for Sites of APR Synthesis:**
Remember **M-LEAF** to recall where these proteins are produced:
*   **M**onocytes
*   **L**iver (Primary site)
*   **E**ndothelial cells
*   **A**dipocytes
*   **F**ibroblasts

### Mechanism of Activation

During an initial [[Termination of Acute Inflammatory Response\|inflammatory response]], innate immune cells such as [[macrophages]] release key pro-inflammatory [[Cytokines|cytokines]] including Interleukin-1 (IL-1), Interleukin-6 (IL-6), and Tumor necrosis factor-alpha (TNF-α). These mediators travel through the bloodstream to the liver and other target tissues, where they stimulate the rapid synthesis and secretion of positive Acute Phase Reactant Proteins.

> [!warning] Diagram Alert
> A flowchart demonstrating macrophages recognizing a pathogen, releasing cytokines like IL-1 and TNF-alpha, which then travel via the bloodstream to the liver, stimulating hepatocytes to synthesize and release acute phase reactant proteins into circulation

### Types of Acute Phase Reactants

Based on their concentration changes during an inflammatory event, APRs are classified into two broad categories:

#### 1. Positive Acute Phase Reactants
These are proteins that *increase* in concentration during inflammation. Their primary roles involve destroying microbes, limiting tissue damage, and promoting immune clearance.

| Protein | Structural & Functional Characteristics | Clinical Significance |
| :--- | :--- | :--- |
| **[[C-Reactive Protein#C-Reactive Protein\|C-reactive protein]] (CRP)** | An acute-phase protein that plays a significant role in the inflammatory response and acts as an opsonin. | Elevated levels are a vital supporting diagnostic marker for conditions like [[acute rheumatic fever]] and post-streptococcal glomerulonephritis. Also elevated in bacterial infections like [[pneumococcal pneumonia]]. |
| **Mannose-binding lectin (MBL)** | A specific host lectin protein that is structurally similar to C1q. It binds specifically to mannose residues located on the microbial surface. | Initiates the lectin complement pathway by complexing with MBL-associated serine protease (MASP) to form the C3 convertase. |
| **Procalcitonin** | A peptide marker whose levels surge during systemic inflammatory responses. | Markedly elevated during severe bacterial infections, routinely used alongside CRP to evaluate infections like lobar pneumonia. |

#### 2. Negative Acute Phase Reactants
These are proteins whose serum concentrations *decrease* exponentially during acute inflammation. The physiological purpose of this downregulation is to conserve vital amino acids so the body can prioritize the mass production of positive APRs necessary for the immediate immunological defense. 

### Clinical Application of APRs

*   **Diagnostic Markers:** Because APRs surge rapidly during tissue damage or infection, measuring their levels (especially C-reactive protein and procalcitonin) serves as an excellent, though non-specific, indicator of systemic inflammation.
*   **Complement Activation:** Proteins like Mannose-binding lectin act as crucial bridges in innate immunity by binding to the microbial surface and triggering the [[complement system]] to mediate pathogen lysis and opsonization.
*   **Disease Monitoring:** Serial measurements of APRs are utilized to monitor the progression of inflammatory diseases and assess a patient's response to therapy (e.g., tracking the resolution of acute rheumatic fever).

**Summary Mnemonic for APRs:**
Remember **"LIVER"**:
*   **L**evels increase or decrease exponentially.
*   **I**nflammatory conditions trigger their release.
*   **V**ital markers for clinical diagnosis (e.g., C-reactive protein).
*   **E**nhance immunity (e.g., Mannose-binding lectin activating the complement system).
*   **R**egulated by cytokines from macrophages.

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
