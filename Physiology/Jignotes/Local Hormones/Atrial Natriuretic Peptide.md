---
status: pending
tags: []
subject: Physiology
topic: Local Hormones
up: 978
---

# Atrial Natriuretic Peptide

### Atrial Natriuretic Peptide (ANP)

Atrial natriuretic peptide (ANP), also known as atrial natriuretic factor (ANF), is a critical local hormone and peptide hormone secreted primarily by the [[heart]]. It plays a major role in the homeostatic regulation of [[Blood Volume Measurement|blood volume]], [[Normal maintenance fluid and electrolyte requirements\|extracellular fluid volume]] (ECFV), and [[blood pressure]].

#### Source and Synthesis
*   **Site of Production:** Secreted primarily by the atrial myocytes (muscle cells of the cardiac atria).
*   **Synthesis:** It is synthesized as a large preprohormone. Upon stimulation, it is cleaved into a biologically active 28-amino acid peptide. 
*   **Genetic Link:** ANP and urodilatin (a renal paracrine hormone) are encoded by the exact same gene but undergo different post-translational processing in different tissues.

> [!warning] Diagram Alert
> Flowchart showing the synthesis of ANP in atrial myocytes, release into the bloodstream, and its target organs (kidney, adrenal gland, and blood vessels) with respective outcomes

#### Stimuli for Secretion
The release of ANP is triggered by conditions that stretch the atrial walls, indicating volume overload:
1.  **Increased Extracellular Fluid Volume (ECFV):** Hypervolemic states increase venous return, leading to atrial stretch.
2.  **Increased Blood Pressure:** Elevated systemic pressure increases cardiac filling pressures.
3.  **Hormonal/Neural Factors:** Increased sympathetic tone, [[Angiotensin|Angiotensin II]], and Endothelin can also stimulate ANP release.

#### Mechanism of Action
*   **Receptors:** ANP binds to specific cell-surface natriuretic peptide receptors (NPR-A, NPR-B, and clearance receptor NPR-C) on target tissues.
*   **Second Messenger:** The primary signaling cascade involves the activation of particulate guanylyl cyclase, leading to an increase in intracellular cyclic guanosine monophosphate (cGMP).

#### Physiological Actions
ANP counteracts the [[renin-angiotensin-aldosterone system]] (RAAS) to lower blood volume and blood pressure. 

| Target Organ | Physiological Action | Mechanism |
| :--- | :--- | :--- |
| **Kidneys** | Increases Glomerular Filtration Rate (GFR) and Renal Blood Flow (RBF) | Dilates the afferent arteriole and constricts the efferent arteriole. |
| | Promotes Natriuresis and Diuresis | Inhibits sodium reabsorption directly in the [[collecting duct]] via epithelial sodium channels (ENaC). |
| | Increases Glomerular capillary expansion | Relaxes mesangial cells, increasing the surface area for filtration. |
| | Inhibits Renin secretion | Acts directly on the juxtaglomerular cells to suppress renin release. |
| **[[Adrenal Cortex]]** | Inhibits [[Aldosterone]] secretion | Acts on the [[zona glomerulosa]] to directly suppress aldosterone synthesis. |
| **[[Blood Vessels]]** | Induces Vasodilation | Increases cGMP in vascular smooth muscle, reducing total peripheral resistance (TPR). |
| | Inhibits Endothelin-1 | Prevents the transcription/secretion of this potent vasoconstrictor. |
| **[[Pituitary Gland]]**| Inhibits [[Antidiuretic Hormone]] (ADH) | Decreases ADH release from the posterior pituitary, preventing water reabsorption. |

#### Mnemonic for ANP Actions
To easily remember the functions of ANP, think of how it **DRAIN**s fluid from the body:
*   **D**iuresis & Dilation (Vasodilation)
*   **R**enin inhibition
*   **A**ldosterone & ADH inhibition
*   **I**ncreases GFR (by relaxing mesangial cells and altering arteriolar tone)
*   **N**atriuresis (sodium excretion)

#### Related Natriuretic Peptides
ANP is part of a larger family of homologous structurally related local hormones:

| Peptide Hormone | Source | Primary Function & Clinical Significance |
| :--- | :--- | :--- |
| **Brain Natriuretic Peptide (BNP)** | Secreted primarily by the ventricular myocytes in response to ventricular stretch. | Acts similarly to ANP. Clinically serves as a crucial diagnostic and prognostic biomarker for [[Heart Failure]]. |
| **C-type Natriuretic Peptide (CNP)** | Endothelial cells, brain, and kidneys. | Primarily a paracrine mediator causing localized vasodilation; minimal circulating levels compared to ANP and BNP. |
| **Urodilatin** | Distal tubule and collecting duct cells of the kidney. | Acts locally to inhibit sodium and water reabsorption; regulates renal function without entering systemic circulation. |

#### Clinical Significance
*   **Heart Failure:** In congestive heart failure, chronic volume overload leads to massive distension of the atria and ventricles. Consequently, circulating levels of both ANP and BNP are significantly elevated. 
*   **Diagnostic Markers:** Measuring BNP (or NT-proBNP) levels is a routine clinical test to diagnose and assess the severity of heart failure.
*   **Therapeutic Uses:** Recombinant forms of natriuretic peptides (e.g., Nesiritide) have been used clinically to manage acute decompensated heart failure by promoting diuresis and vasodilation.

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
