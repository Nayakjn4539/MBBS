---
status: pending
tags: []
subject: Pathology
topic: Inflammation And Repair
up: 56
---

# Complement System

### Overview of the Complement System

The **Complement system** is a tightly regulated cascade of more than 20 circulating **[[plasma proteins]]** and cell-surface receptors that play a critical role in host defense and inflammation. These proteins are primarily synthesized in the **liver** and circulate in the blood in an inactive precursor form. Upon activation, they function as powerful **plasma-derived mediators** of acute inflammation.

The critical step in all complement reactions is the proteolysis of the third component, **C3**, into active fragments.

> [!warning] Diagram Alert
> flowchart showing the three pathways of complement activation converging at c3 convertase and ultimately forming the membrane attack complex

### Pathways of Complement Activation

The cleavage of **C3** is the central event of the complement cascade and can be triggered by three distinct pathways:

1. **Classical pathway**: 
   * Triggered by the binding of **C1** to **antigen-antibody complexes** (specifically involving IgM or IgG antibodies).
2. **Alternative pathway**: 
   * Triggered by complex **microbial surface molecules** (e.g., bacterial endotoxins or lipopolysaccharides) or snake venoms, acting independently of antibodies. This pathway is a key component of innate immunity.
3. **Lectin pathway**: 
   * Triggered when plasma **mannose-binding lectin** binds to specific carbohydrates (mannose residues) present on the surface of pathogenic microbes.

*All three pathways converge to form an enzyme called **C3 convertase**, which splits C3 into two biologically active fragments: **C3a** and **C3b**.*

### Effector Functions of the Complement System

Once activated, the complement cascade generates several breakdown products that mediate different aspects of the inflammatory response.

#### 1. Vascular Phenomena (Anaphylatoxins)
Fragments **C3a**, **C5a**, and to a lesser extent **C4a**, are potent mediators of vascular changes. 
* They stimulate the release of **[[histamine]]** and **[[serotonin]]** from **mast cells** and **[[basophils]]**.
* This results in massive vasodilation and increased vascular permeability, mimicking the effects of anaphylaxis (hence the term **anaphylatoxins**).

#### 2. Leukocyte Activation, Adhesion, and Chemotaxis
* **C5a** is a powerful chemotactic agent. It attracts various leukocytes, primarily **[[Leukocyte Classification#Neutrophils|neutrophils]]**, but also **[[monocytes]]**, **[[Neutrophil Structure and Function|eosinophils]]**, and **basophils**, to the site of inflammation.
* **C5a** also activates the lipoxygenase pathway of **arachidonic acid metabolism** in leukocytes, leading to the further release of inflammatory mediators like leukotrienes.

#### 3. Phagocytosis (Opsonization)
* **C3b** (and its cleavage product **iC3b**) act as highly effective **opsonins**.
* When **C3b** coats the surface of a microbe, it is readily recognized by specific complement receptors on **phagocytes** (macrophages and neutrophils), drastically enhancing the efficiency of **[[Phagocytosis|phagocytosis]]**.

#### 4. Direct Cell Lysis
* The terminal phase of the complement cascade involves the assembly of C5b, C6, C7, C8, and multiple molecules of C9 to form the **Membrane attack complex** (**MAC**).
* The **MAC** drills pores into the lipid bilayer of microbial cell membranes, disrupting osmotic balance and leading to cell lysis and death.

---

### Mnemonic to Remember Complement Functions

> **C3a, C4a, C5a**: **A**naphylatoxins (Activate mast cells)
> **C3b**: **B**inds **B**acteria (**Opsonization**)
> **C5a**: **A**ttracts neutrophils (**Chemotaxis**)
> **C5b-9**: Pokes holes (Membrane Attack Complex / MAC)

---

### Table: Summary of Key Complement Proteins and Their Roles

| Complement Protein | Primary Inflammatory Function | Mechanism of Action |
| :--- | :--- | :--- |
| **C3a** | Vasodilation & Permeability | Induces histamine release from mast cells (**anaphylatoxin**) |
| **C4a** | Vasodilation & Permeability | Weak **anaphylatoxin** |
| **C5a** | Chemotaxis & Vasodilation | Recruits **neutrophils** and stimulates mast cells |
| **C3b** | Opsonization | Coats microbes to promote **phagocytosis** |
| **C3d** | Adaptive Immunity Link | Binds to B-cells to promote **antibody formation** |
| **C5b-9** | Direct Cytotoxicity | Forms the **Membrane attack complex** (**MAC**) for cell lysis |

### Regulatory Mechanisms and Associated Disorders

To prevent uncontrolled tissue damage to the host's own cells, the complement system is heavily regulated by specific inhibitor proteins. Genetic or acquired defects in these regulators lead to severe diseases.

* **C1 inhibitor** (C1-INH): Blocks the activation of C1 in the classical pathway. 
  * *Deficiency:* Leads to **Hereditary angioedema**, characterized by episodic, life-threatening swelling of the skin, airways, and mucosal surfaces.
* **Decay-accelerating factor** (**DAF** or CD55) and **CD59**: These are GPI-anchored surface proteins that prevent MAC formation on the surface of normal host cells.
  * *Deficiency:* An acquired mutation in the *PIGA* gene (which synthesizes the GPI anchor) leads to the absence of DAF and CD59. This causes **[[Paroxysmal nocturnal hemoglobinuria]]** (**PNH**), resulting in complement-mediated intravascular hemolysis.
* **Early Complement Deficiencies (C1, C2, C4)**: Strongly associated with the development of autoimmune diseases, most notably **[[Systemic lupus erythematosus]]** (**SLE**).
* **Late Complement Deficiencies (C5-C9)**: Inability to form the MAC leaves patients highly susceptible to recurrent infections by **Neisseria species** (e.g., *Neisseria meningitidis*).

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
