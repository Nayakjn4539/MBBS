---
status: pending
tags: []
subject: Pathology
topic: Inflammation And Repair
up: 40
---

# Leukocyte Recruitment

### Overview of Leukocyte Recruitment

Leukocyte recruitment is a critical, multi-step process in [[acute inflammation]] where white blood cells are delivered from the vascular lumen to the site of tissue injury or [[Hospital Infection Control|infection]]. Because circulating leukocytes normally flow in the center of the bloodstream, they must undergo a coordinated sequence of events to exit the blood vessel and reach the offending agent. 

> [!warning] Diagram Alert
> flowchart showing the sequence of leukocyte recruitment from margination to phagocytosis

### Sequence of Events in Leukocyte Recruitment

The journey of a leukocyte from the vascular lumen to the interstitial tissue is divided into distinct, sequentially regulated phases:

#### 1. Margination and Pavementing
*   Normally, red blood cells flow in the center of the vessel (axial flow), pushing the larger white blood cells to the periphery. 
*   During inflammation, vasodilation leads to increased vascular permeability and fluid loss, causing the blood flow to slow down (a process called stasis). 
*   This haemodynamic change allows leukocytes to accumulate at the periphery of the blood vessel and make contact with the endothelial surface, a process termed margination. When they line the endothelial surface extensively, it is referred to as **pavementing**.

#### 2. Rolling
*   Leukocytes transiently attach and detach from the [[Mechanisms maintining Fluidity of Blood|endothelium]], tumbling along the vessel surface.
*   This weak, transient adhesion is mediated by a family of proteins called selectins.
*   The selectins bind to Sialyl-Lewis X modified glycoproteins on the surface of the interacting cells.
*   **Key Molecules:**
    *   **P-selectin:** Found on endothelial cells and [[platelets]] (stored in Weibel-Palade bodies).
    *   **E-selectin:** Expressed on endothelial cells after activation.
    *   **L-selectin:** Present on the surface of most [[Functions of Blood|leukocytes]].

#### 3. Firm Adhesion
*   The leukocytes eventually stop rolling and firmly attach to the endothelial cells.
*   This process is driven by the interaction between integrins on the leukocytes and their corresponding ligands on the endothelial cells.
*   Inflammatory [[Cytokines\|cytokines]] (like TNF and [[Cytokines|IL-1]]) activate the endothelial cells to express adhesion molecules, while [[chemokines]] activate the leukocytes, converting their integrins from a low-affinity state to a high-affinity state.
*   **Key Molecules:**
    *   **Beta-1 integrin** (VLA-4) binds to **VCAM-1** (Vascular Cell Adhesion Molecule 1).
    *   **Beta-2 integrin** (LFA-1, Mac-1) binds to **ICAM-1** (Intercellular Adhesion Molecule 1).

#### 4. Transmigration (Diapedesis)
*   Following firm adhesion, leukocytes squeeze through the intercellular gaps between endothelial cells to cross the basement membrane and enter the extravascular space.
*   This migration is facilitated by homotypic interactions (the same molecule on both cells binding to each other).
*   **Key Molecule:** **PECAM-1** (Platelet Endothelial Cell Adhesion Molecule-1), also known as **CD31**.

#### 5. Chemotaxis
*   Once in the interstitial tissue, leukocytes move directly toward the site of injury along a chemical gradient, a process known as chemotaxis.
*   They extend pseudopods that anchor to the [[Pathogenesis of Atherosclerosis|extracellular matrix]] and pull the cell forward.

> [!warning] Diagram Alert
> illustration showing a blood vessel with leukocytes undergoing rolling, adhesion, and transmigration through the endothelial layer

### Major Chemotactic Agents

Leukocytes are drawn to the site of injury by specific chemical mediators, which can be categorized into exogenous and endogenous sources:

*   **Exogenous Chemoattractants:**
    *   Bacterial cell wall products (specifically peptides containing N-formylmethionine).
*   **Endogenous Chemoattractants:**
    *   **C5a** (a component of the [[complement system]]).
    *   **[[Leukotrienes|Leukotriene B4]]** or **LTB4** (an [[arachidonic acid]] metabolite).
    *   **IL-8** (a chemokine that is highly specific for neutrophils).

> **Mnemonic for Chemotactic Agents:**
> **C**all **L**eukocytes **I**nto **B**attle!
> **C** = **C5a**
> **L** = **LTB4**
> **I** = **IL-8**
> **B** = **Bacterial products** (N-formylmethionine)

### Summary of Receptors and Ligands

| Step in Recruitment | Leukocyte Molecule | Endothelial Molecule |
| :--- | :--- | :--- |
| **Rolling** | Sialyl-Lewis X | E-selectin, P-selectin |
| **Rolling** | L-selectin | GlyCam-1, CD34 |
| **Adhesion** | Beta-2 integrin (LFA-1, Mac-1) | ICAM-1 |
| **Adhesion** | Beta-1 integrin (VLA-4) | VCAM-1 |
| **Transmigration** | PECAM-1 (CD31) | PECAM-1 (CD31) |

### Clinical Correlates: Leukocyte Adhesion Deficiencies (LAD)

Defects in the molecules responsible for leukocyte recruitment lead to profound clinical syndromes characterized by compromised innate immunity.

#### Leukocyte Adhesion Deficiency Type I (LAD-I)
*   **Pathogenesis:** Autosomal recessive defect in the synthesis of the CD18 subunit of **Beta-2 integrin**.
*   **Mechanism Impaired:** Fails to achieve firm **adhesion** to the endothelium.
*   **Clinical Features:** 
    *   Recurrent bacterial infections.
    *   Absence of pus formation (because [[Leukocyte Classification#Neutrophils|neutrophils]] cannot reach the tissue).
    *   Classic presentation: **Delayed separation of the umbilical cord**.

#### Leukocyte Adhesion Deficiency Type II (LAD-II)
*   **Pathogenesis:** Autosomal recessive defect in the synthesis of the **Sialyl-Lewis X** modified glycoprotein.
*   **Mechanism Impaired:** Fails to effectively undergo **rolling** along the endothelium.
*   **Clinical Features:** Similar to LAD-I but milder, accompanied by severe intellectual disability and growth retardation.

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
