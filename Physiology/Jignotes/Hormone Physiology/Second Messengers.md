---
status: pending
tags: []
subject: Physiology
topic: Hormone Physiology
up: 822
---


# Second Messengers in Hormone Physiology

Second messengers are intracellular signaling molecules released by the cell in response to exposure to extracellular signaling molecules (the "first messengers," such as hormones, neurotransmitters, or local mediators). They trigger physiological changes such as proliferation, differentiation, migration, survival, and apoptosis. 

Because many [[peptide hormones]] and [[catecholamines]] cannot cross the [[cell membrane]] lipid bilayer, they bind to a membrane receptor, which transduces the signal into the cell via these second messenger systems.

### Primary Functions of Second Messengers
*   **Signal Amplification:** A single hormone-receptor complex can stimulate the production of thousands of second messenger molecules, resulting in a massive cascade effect (e.g., microgram amounts of [[glucagon]] can rapidly double blood glucose levels).
*   **Signal Transduction:** They relay signals from receptors on the cell surface to target molecules in the cytosol or nucleus.
*   **Short-term effects:** Altering enzyme function or triggering [[exocytosis]].
*   **Long-term effects:** Altering gene transcription and protein synthesis.

> [!warning] Diagram Alert
> Flowchart demonstrating the cascade amplifying mechanism of a hormone binding to a G-protein coupled receptor leading to second messenger generation and cellular response

---

### Major Second Messenger Systems

#### 1. The Cyclic AMP (cAMP) Pathway
This is one of the most widely used second messenger systems in the body, primarily linked to [[G-protein coupled receptors]] (GPCRs).

*   **Mechanism:**
    1.  The hormone (first messenger) binds to a specific [[G Proteins|GPCR]] on the cell membrane.
    2.  This activates the stimulatory G-protein (Gs) by exchanging GDP for GTP. (Note: Gi proteins inhibit this process).
    3.  The activated Gs alpha subunit stimulates the membrane-bound enzyme [[Adenylyl Cyclase-cAMP System|Adenylate cyclase]] (or adenylyl cyclase).
    4.  Adenylate cyclase catalyzes the conversion of intracellular [[Adenosine Triphosphate|ATP]] into [[Cyclic AMP]] (cAMP).
    5.  cAMP activates [[Protein Kinase|Protein Kinase A]] (PKA).
    6.  PKA phosphorylates specific intracellular proteins/enzymes, leading to the ultimate cellular response (e.g., converting phosphorylase *b* to phosphorylase *a* in [[glycogenolysis]]).

#### 2. The Phospholipid-Phospholipase C (IP3/DAG) Pathway
Some hormones exert their actions by breaking down membrane phospholipids to generate multiple second messengers.

*   **Mechanism:**
    1.  The hormone binds to a specific GPCR activating the Gq protein.
    2.  Gq activates the enzyme Phospholipase C (PLC) attached to the inside of the cell membrane.
    3.  PLC cleaves the membrane phospholipid Phosphatidylinositol 4,5-bisphosphate (PIP2) into two distinct second messengers:
        *   **Inositol trisphosphate (IP3):** Diffuses into the cytosol and mobilizes calcium ions (Ca2+) from the [[endoplasmic reticulum]] (or sarcoplasmic reticulum). 
        *   **Diacylglycerol (DAG):** Remains in the lipid bilayer and activates Protein Kinase C (PKC).
    4.  The combined elevation in intracellular calcium and PKC activation triggers diverse cellular responses such as smooth muscle contraction, secretion, and cell growth.

#### 3. The Calcium-Calmodulin System
Calcium itself acts as a potent second messenger, often in conjunction with the IP3 pathway or via voltage-gated calcium channels.

*   **Mechanism:**
    1.  Intracellular [[calcium]] levels increase (via IP3-mediated release or influx through plasma membrane channels).
    2.  Ca2+ binds to [[Calmodulin]] (a ubiquitous intracellular calcium-binding protein).
    3.  The Calcium-calmodulin complex changes conformation and activates or inhibits various Calmodulin-dependent kinases (CaM kinases).
    4.  These kinases phosphorylate target proteins to regulate processes like [[smooth muscle contraction]] (via myosin light-chain kinase).

#### 4. The Cyclic GMP (cGMP) Pathway
Similar to cAMP, but utilizes guanosine triphosphate.

*   **Mechanism:**
    1.  Activated by factors like [[Nitric oxide]] (NO) or [[Atrial natriuretic peptide]] (ANP).
    2.  Stimulates Guanylyl cyclase (either soluble in the cytosol for NO, or membrane-bound for ANP).
    3.  Converts GTP into Cyclic GMP (cGMP).
    4.  cGMP activates Protein Kinase G (PKG), which leads to effects like vascular smooth muscle relaxation (vasodilation).

---

### Table: Hormones and their Second Messengers

| Second Messenger System | Examples of Hormones utilizing this pathway |
| :--- | :--- |
| **cAMP (Increased)** | Glucagon, [[Corticotropin-releasing hormone]] (CRH), [[Growth hormone-releasing hormone]] (GHRH), [[Gonadotropin-releasing hormone]] (GnRH), [[Follicle-stimulating hormone]] (FSH), [[Luteinizing hormone]] (LH), [[Antidiuretic hormone]] (ADH) via V2 receptors, [[Norepinephrine]] via β1 receptors. |
| **cAMP (Decreased)** | [[Somatostatin]], Norepinephrine via α2 receptors. |
| **IP3, DAG, & Calcium** | [[Acetylcholine]] (via M3 receptors), [[Cholecystokinin#Cholecystokinin\|Cholecystokinin]] (CCK), [[Gastrin]], [[Oxytocin]], [[Angiotensin\|Angiotensin II]], Norepinephrine via α1 receptors, [[Histamine]] (via H1 receptors). |
| **cGMP** | Atrial natriuretic peptide (ANP), Nitric oxide (NO). |

> **Mnemonic for cAMP-dependent Hormones:**
> **FLAT CHAMP**
> **F**SH, **L**H, **A**CTH, **T**SH, **C**RH, **H**CG, **A**DH (V2), **M**SH, **P**TH
> *(Add Glucagon and Calcitonin to complete the main list for board exams!)*

---

### Relevance in Clinical Medicine & Pathology
*   **[[Cholera]]:** The cholera toxin irreversibly activates the Gs protein in intestinal epithelial cells. This results in persistently high cAMP levels, causing massive secretion of chloride and water into the gut lumen, leading to severe secretory diarrhea.
*   **[[Pertussis]]:** The pertussis toxin disables Gi proteins (which normally inhibit adenylate cyclase). This also results in elevated cAMP levels in respiratory cells, contributing to "whooping cough".
*   **Phosphodiesterase inhibitors:** Drugs like Sildenafil (Viagra) inhibit the breakdown of cGMP by phosphodiesterase type 5 (PDE5). The prolonged elevation of cGMP sustains smooth muscle relaxation and vasodilation.

---

```dataviewjs
const current = dv.current();

if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);
    if (!isNaN(upValue)) {
        const subjectFolder = current.file.folder.split("/")[0];
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        const currentIndex = series.findIndex(p => p.file.path === current.file.path);
        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        let nav = "---\n**";
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }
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
