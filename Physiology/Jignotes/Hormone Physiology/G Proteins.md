---
status: pending
tags: []
subject: Physiology
topic: Hormone Physiology
up: 821
---
# G Proteins

### **Overview of G Proteins**
G proteins (Guanosine triphosphate-binding proteins) are vital intracellular signaling proteins that act as molecular switches in hormone physiology. They couple plasma membrane receptorsâ€”specifically [[G Proteins|G protein-coupled receptors]] (GPCRs)â€”to intracellular effector enzymes or ion channels, thereby translating extracellular hormonal signals into specific intracellular functional changes via [[second messengers]].

### **Mechanism of Action**
*   **Binding:** A [[Functional Organization Of The Human Body And Control Of Internal Environment\|hormone]] (the first messenger) binds to a specific GPCR on the [[cell membrane]]. 
*   **Activation:** This interaction triggers a conformational change, exchanging bound GDP for GTP, which activates the associated heterotrimeric G protein.
*   **Signal Transduction:** The activated G protein (specifically its alpha subunit) dissociates and modulates the activity of specific target proteins (such as metabolic enzymes or [[transport proteins]]), leading to the generation of second messengers.
*   **Cellular Response:** These messengers subsequently alter cellular activities, including protein synthesis, ion transport, [[Cellular Metabolism|metabolism]], and gene expression.

> [!warning] Diagram Alert
> Schematic representation of a hormone binding to a GPCR, leading to G protein activation, subsequent effector enzyme interaction, and second messenger generation

### **Types of G Proteins and Effector Pathways**
G proteins are functionally classified based on the specific effector enzymes they regulate and the subsequent second messengers they generate.

| Type of G Protein | Effector Enzyme | Second Messenger(s) Generated | Cellular Action / Kinase Activated | Common Hormone Examples |
| :--- | :--- | :--- | :--- | :--- |
| **Gs protein** (Stimulatory) | Activates [[Adenylyl Cyclase-cAMP System\|Adenylyl cyclase]] | Increases [[Cyclic AMP]] (cAMP) | Activates Protein kinase A (PKA) | [[Growth Hormone-Releasing Hormone\|GHRH]], CRH, [[Gonadotropin-Releasing Hormone\|GnRH]], [[Follicle-Stimulating Hormone\|FSH]], [[Luteinizing Hormone\|LH]], [[Norepinephrine]] (via Î²1 receptors), [[Antidiuretic Hormone\|ADH]] (via V2 receptors) |
| **Gi protein** (Inhibitory) | Inhibits Adenylyl cyclase | Decreases Cyclic AMP (cAMP) | Decreases Protein kinase A (PKA) activity | Norepinephrine (via Î±2 receptors), [[Somatostatin]] |
| **Gq protein** | Activates Phospholipase C (PLC) | Increases Inositol triphosphate (IP3) and Diacylglycerol (DAG) | Increases intracellular [[Calcium\|Calcium ions]], activates Protein kinase C (PKC) | Norepinephrine (via Î±1 receptors), [[Cholecystokinin#Cholecystokinin\|Cholecystokinin]] (CCK), [[Angiotensin\|Angiotensin II]] |

### **Key Second Messenger Systems Mediated by G Proteins**

#### 1. [[Adenylyl Cyclase-cAMP System]] (via Gs protein / Gi protein)
*   Activation of adenylyl cyclase converts intracellular [[Adenosine Triphosphate|ATP]] into cAMP.
*   cAMP acts as the second messenger to activate cAMP-dependent protein kinases (like PKA), which phosphorylate specific target proteins or [[Enzyme|enzymes]] to dictate the physiologic response.
*   *Signal Termination:* The signal is turned off when cAMP is degraded by the enzyme phosphodiesterase (PDE).

#### 2. Membrane Phospholipid-Phospholipase System (via Gq protein)
*   Activation of Phospholipase C cleaves the membrane phospholipid PIP2 (Phosphatidylinositol biphosphate) into two active components: IP3 and DAG.
*   **IP3:** Diffuses into the cytoplasm and mobilizes calcium ions from the [[endoplasmic reticulum]] (or [[Release of Calcium Ions by Sarcoplasmic Reticulum|sarcoplasmic reticulum]]), leading to the activation of calcium-binding proteins like [[calmodulin]].
*   **DAG:** Remains anchored in the cell membrane and, synergistically with the mobilized calcium ions, activates Protein kinase C (PKC) to phosphorylate multiple target proteins.

### **Clinical Significance & Pathophysiology**
Dysfunctions in G protein signaling can lead to significant systemic and endocrine manifestations.

*   **Genetic Mutations:** Both loss-of-function and gain-of-function mutations in the genes encoding for heterotrimeric G proteins or their receptors cause severe endocrine disorders. For instance, McCune-Albright syndrome involves a somatic mutation resulting in constitutive activation of a Gs protein, leading to autonomous endocrine hyperfunction (e.g., [[precocious puberty]]).
*   **Bacterial Toxins:** Certain pathogenic bacteria produce toxins that chemically modify and hijack normal G protein function.
    *   **Cholera toxin:** Irreversibly activates the Gs protein in intestinal [[Simple diffusion|epithelial cells]], causing massive cAMP accumulation that results in severe, life-threatening secretory diarrhea.
    *   **Pertussis toxin:** Irreversibly inactivates the Gi protein, preventing the normal inhibition of adenylyl cyclase and leaving target cells in a hyperactive state.
*   **Receptor Regulation:** Prolonged exposure to a hormone can down-regulate or desensitize the G protein-coupled receptors, causing conditions related to hormone resistance.

> **Mnemonic for the Gq-Coupled System:**
> To easily remember the Gq-coupled breakdown process, remember: **"PIP splits into a DAGger and 3 IPads"**
> *(PIP2 â†’ DAG + IP3)*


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
