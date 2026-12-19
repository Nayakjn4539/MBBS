---
status: pending
tags: []
subject: Pathology
topic: Kidney
up: 678
---

# Mediators of Glomerular Injury

### Mechanisms of Glomerular Injury

Glomerular injury is a complex pathophysiological process primarily driven by immune mechanisms, though non-immune and metabolic factors also play critical roles in disease progression. 

#### 1. Antibody-Mediated Glomerular Injury
Antibodies can cause injury either by reacting *in situ* with antigens within the glomerulus or by trapping circulating antigen-antibody complexes.

*   **In Situ Immune Complex Deposition**:
    *   **Fixed Intrinsic Tissue Antigens:** Antibodies directly target normal structural components of the glomerular basement membrane (GBM).
        *   *Example:* [[Goodpasture syndrome]] (Anti-GBM nephritis). The antibody is specifically directed against the noncollagenous domain of the alpha-3 chain of collagen type IV.
        *   *Immunofluorescence (IF) Pattern:* Homogeneous, diffuse, and **linear pattern**.
    *   **Planted Antigens:** Antibodies react with antigens that are not normally present in the kidney but have localized (planted) in the glomerulus.
        *   *Endogenous sources:* [[DNA]], nuclear proteins.
        *   *Exogenous sources:* Infectious agents (bacteria, viruses, parasites) and drugs.
        *   *IF Pattern:* **Granular pattern**.

*   **Circulating Immune Complex Deposition**:
    *   The antigen is not of glomerular origin. Instead, antigen-antibody complexes form in the systemic circulation and subsequently become trapped in the glomerular filtration barrier.
    *   *Examples:* Serum sickness, [[Systemic lupus erythematosus]] (SLE), and Post-streptococcal glomerulonephritis (PSGN).
    *   *IF Pattern:* **Granular pattern**.

#### 2. Cell-Mediated Immune Injury
*   Sensitized [[T cells]] cause glomerular injury independent of autoantibodies.
*   *Example:* In [[Minimal change disease]] (lipoid nephrosis), glomerular damage and the subsequent [[proteinuria]] are mediated by [[Cytokines|cytokines]] released from [[T lymphocytes]], leading to the functional effacement of podocyte foot processes.

---

### Mediators of Glomerular Damage

Once immune complexes deposit or immune cells are activated, they recruit various **cellular** and **soluble mediators** that inflict the actual tissue destruction and altering of the filtration barrier.

> [!warning] Diagram Alert
> Flowchart illustrating the activation cascade of cellular and soluble mediators leading to glomerular basement membrane degradation and proteinuria

#### Cellular Mediators
*   **[[Leukocyte Classification#Neutrophils|Neutrophils]] and [[Monocytes]]:** Recruited heavily by complement activation (specifically C5a). They release localized proteases which degrade the GBM, and [[reactive oxygen species]] (ROS) causing severe cellular damage.
*   **[[Macrophages]] and T lymphocytes:** Infiltrate the glomerulus in more severe or chronic lesions (such as crescentic glomerulonephritis) and release a barrage of cytokines and ROS.
*   **[[Platelets]]:** Aggregate during immune injury, releasing [[eicosanoids]] and growth factors (like platelet-derived growth factor), which lead to vascular micro-occlusion and mesangial cell proliferation.
*   **Resident Glomerular Cells:** Mesangial cells can be stimulated to produce their own inflammatory mediators (ROS, cytokines, proteases) and excess extracellular matrix, leading to progressive [[glomerulosclerosis]].

#### Soluble Mediators
*   **[[Complement system]]:** Activation via the classical or alternate pathways is a hallmark of many glomerular diseases.
    *   **C5a** acts as a highly potent chemotactic factor for neutrophils.
    *   **Membrane attack complex (MAC, C5b-C9):** Causes direct cell lysis. In membranous glomerulonephritis, damage to the GBM is directly mediated by the MAC terminal complex on podocytes without requiring significant leukocytic infiltration.
*   **Cytokines and [[Chemokines]]:** Interleukin-1 (IL-1), Tumor necrosis factor (TNF), and others promote leukocyte adhesion and the proliferation of resident renal cells.
*   **Coagulation system:** Fibrin frequently leaks into Bowman's space following capillary wall injury, acting as a major stimulus for the proliferation of parietal epithelial cells and the formation of cellular crescents in rapidly progressive glomerulonephritis (RPGN).

> **Mnemonic:** **C**ells **C**an **C**ause **G**lomerular **P**athology
> *   **C**omplement (MAC, C5a)
> *   **C**ytokines/Chemokines
> *   **C**oagulation factors (Fibrin)
> *   **G**rowth factors (PDGF)
> *   **P**roteases & **P**latelets

---

### Non-Immunological Mechanisms of Glomerular Injury

Not all glomerular injury is immune-mediated. Various other systemic or localized insults can damage the nephron over time. 

> **Mnemonic for Non-Immunological Causes:** **I HID M**e
> *   **I**nfectious disease
> *   **H**aemodynamic injury
> *   **I**nherited conditions
> *   **D**eposition diseases
> *   **M**etabolic injury

| Mechanism Category | Key Examples | Pathological Feature |
| :--- | :--- | :--- |
| **Metabolic** | [[Diabetes mellitus]] | Leads to non-enzymatic glycosylation, GBM thickening, and formation of Kimmelstiel-Wilson lesions. |
| **Haemodynamic** | Systemic [[Systemic hypertension\|hypertension]] | Causes progressive vascular occlusion, hyaline arteriolosclerosis, and ischaemic glomerular loss. |
| **Deposition** | [[Amyloidosis]], [[Multiple myeloma]] | Fibril deposition (e.g., AL/AA types), or toxicity from Bence Jones proteins precipitating as tubular casts. |
| **Infectious** | HIV, Hepatitis B/C | Can trigger secondary immune complex formations or direct viral cytopathic effects on renal cells. |
| **Inherited** | [[Alport syndrome]] | Genetic mutation leading to defective collagen type IV, manifesting as splitting and lamination of the GBM. |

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
