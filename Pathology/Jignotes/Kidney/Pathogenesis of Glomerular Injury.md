---
status: pending
tags: []
subject: Pathology
topic: Kidney
up: 675
---

# Pathogenesis of Glomerular Injury

Glomerular injury occurs through two broad pathogenetic pathways: **Immunological Mechanisms** and **Non-Immunological Mechanisms**.

#### 1. Immunological Mechanisms
Antibody-mediated injury is the most common underlying cause of primary [[glomerulonephritis]].

##### A. Antibody-Mediated Injury
*   **In Situ Immune Complex Deposition:**
    *   **Fixed Intrinsic Tissue Antigens:** Antibodies directly target normal, naturally occurring structural components of the glomerular basement membrane (GBM).
        *   *Example:* Anti-GBM nephritis ([[Goodpasture syndrome]]). The targeted antigen is the non-collagenous domain of the alpha-3 chain of collagen type IV.
        *   *Microscopy:* [[Immunofluorescence]] shows a characteristic homogeneous, diffuse, and **linear pattern**.
    *   **Planted Antigens:** Antibodies react with non-glomerular antigens that have previously filtered from the blood and localized (planted) in the glomerulus. These can be exogenous (e.g., bacterial products) or endogenous (e.g., [[DNA]] in [[systemic lupus erythematosus]]).
*   **Circulating Immune Complex Deposition:** Antigen-antibody complexes form systemically in the circulation and are subsequently trapped within the glomerular capillary network.
    *   *Microscopy:* Immunofluorescence displays a characteristic **granular pattern** (often described as "lumpy-bumpy"). 
    *   *Electron Microscopy (EM):* Immune complexes appear as electron-dense deposits that can be subepithelial, subendothelial, or mesangial. For example, subepithelial deposits with a "spike and dome" appearance are the hallmark of [[membranous nephropathy]].

##### B. Complement Activation and Leukocyte-Mediated Damage
*   **Complement Cascade Activation:** The deposition of immune complexes strongly activates the [[complement system]].
*   **Membrane Attack Complex (MAC):** The terminal complement complex (C5b-C9) directly damages podocytes and [[Simple diffusion|epithelial cells]], a mechanism particularly prominent in membranous glomerulonephritis.
*   **Neutrophil Recruitment:** The complement byproduct **C5a** acts as a potent chemotactic factor, heavily recruiting [[Leukocyte Classification#Neutrophils|neutrophils]] to the site of deposition.
*   **Cellular Damage:** Recruited neutrophils and [[macrophages]] release destructive proteases, [[reactive oxygen species]], and [[Cytokines|cytokines]] causing profound structural damage to the [[Role of capillary endothelium, basement membrane, and podocytes#Glomerular Filtration Barrier|glomerular filtration barrier]].

> [!warning] Diagram Alert
> flowchart showing the sequence of antibody deposition complement activation neutrophil recruitment and subsequent glomerular basement membrane destruction

#### 2. Non-Immunological Mechanisms
Various systemic, metabolic, and genetic factors can induce profound glomerular damage without a direct immune-mediated attack.

**Mnemonic:** To remember the non-immunologic mechanisms, just remember that without immunity, **HIM DI**es (**HIM DI**):
*   **H**aemodynamic
*   **I**nfectious
*   **M**etabolic
*   **D**epositions
*   **I**nherited

*   **Haemodynamic Glomerular Injury:** Systemic [[Systemic hypertension|hypertension]] induces immense mechanical and vascular stress on the delicate glomerular capillaries, leading to endothelial damage, hyaline arteriolosclerosis, and ultimately [[nephrosclerosis]].
*   **Infectious Diseases:** Viral infections such as [[HIV  AIDS|HIV]], hepatitis B virus, and [[Hepatitis C|hepatitis C virus]] can directly or indirectly induce structural changes and sclerosis within the glomerulus.
*   **Metabolic Glomerular Injury:**
    *   *Example:* [[Diabetic nephropathy]].
    *   *Mechanism:* Chronic hyperglycemia causes non-enzymatic glycosylation of proteins, leading to a thickened glomerular basement membrane and massive mesangial matrix expansion. This forms characteristic, acellular, laminated nodules known as Kimmelstiel-Wilson lesions (nodular glomerulosclerosis).
*   **Deposition Diseases:**
    *   *Examples:* [[Amyloidosis]] and cryoglobulinaemia.
    *   *Mechanism:* The extracellular deposition of abnormal, misfolded proteins (like amyloid fibrils) physically compresses and obliterates the glomerular architecture. Amyloid is confirmed by an apple-green birefringence under polarized light when stained with Congo red.
*   **Inherited/Genetic Defects:**
    *   *Examples:* [[Alport syndrome]] and [[Lysosomal Storage Diseases|Fabry disease]].
    *   *Mechanism:* Inherited mutations in structural proteins (e.g., a genetic defect in collagen type IV in Alport syndrome) lead to progressive splitting, lamellation, and thinning of the glomerular basement membrane. This often presents clinically with [[haematuria]] alongside [[sensorineural deafness]].

#### Summary of Pathogenetic Mechanisms

| Mechanism Category | Example Disease | Key Pathological Feature |
| :--- | :--- | :--- |
| **Antibody-Mediated (In situ fixed)** | Goodpasture syndrome | Linear IgG deposition on IF |
| **Antibody-Mediated (Circulating)** | Post-streptococcal glomerulonephritis | Granular IgG/C3 deposits on IF |
| **Metabolic Injury** | Diabetic nephropathy | Kimmelstiel-Wilson nodules |
| **Haemodynamic Injury** | Systemic hypertension | Hyaline arteriolosclerosis |
| **Inherited Defect** | Alport syndrome | Defective collagen type IV synthesis |
| **Deposition Disease** | Renal amyloidosis | Amyloid deposits obliterating the glomerulus |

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
