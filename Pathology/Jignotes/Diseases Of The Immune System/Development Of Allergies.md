---
status: pending
tags: []
subject: Pathology
topic: Diseases Of The Immune System
up: 156
---


# Development of Allergies ([[Type I Hypersensitivity]])

Type I hypersensitivity (commonly referred to as an allergy) is a rapid immunologic reaction occurring in a previously sensitized individual. It is triggered by the binding of an exogenous antigen, known as an allergen, to an IgE antibody residing on the surface of mast cells and [[basophils]]. 

> [!warning] Diagram Alert
> sequence of events in type i hypersensitivity showing initial allergen exposure, sensitization of mast cells, and subsequent degranulation

### Pathogenesis and Sequence of Events
The development of an allergic reaction occurs in two main stages: initial sensitization and subsequent activation upon re-exposure.

**1. Sensitization Phase (First Exposure)**
*   Introduction of an allergen (e.g., pollen, food, insect venom) initiates an immune response in genetically susceptible individuals.
*   [[Antigen Presenting Cells|Antigen-presenting cells]] process the allergen and present it to naïve T cells, driving their differentiation into Th2 cells.
*   Th2 cells secrete specific [[Cytokines|cytokines]], primarily **IL-4**, **IL-5**, and **IL-13**.
*   **IL-4** and **IL-13** stimulate B cells to undergo class switching and produce specific IgE antibody.
*   The produced IgE antibody binds avidly to high-affinity FcεRI receptors located on the surface of tissue mast cells and circulating basophils. The individual is now "sensitized."

**2. Activation Phase (Subsequent Exposure)**
*   Upon re-exposure, the allergen binds to and cross-links the adjacent IgE antibody molecules already attached to the mast cells.
*   This cross-linking triggers intracellular signaling that leads to rapid mast cell degranulation and the release of powerful [[Type I Hypersensitivity Reaction#Inflammatory Mediators|inflammatory mediators]].

### Key Cells in Allergic Reactions
*   **Th2 cells**: A subset of helper T cells that orchestrate the allergic response by secreting cytokines (IL-4, IL-5, IL-13) that drive IgE antibody production and activate [[Neutrophil Structure and Function|eosinophils]].
*   **Mast cells**: Bone marrow-derived cells abundantly distributed in subepithelial tissues and near blood vessels. They store preformed mediators in granules and synthesize lipid mediators upon activation.
*   **Basophils**: Circulating counterparts to mast cells that also express FcεRI receptors and release similar mediators.
*   **Eosinophils**: Recruited during the late-phase reaction by mediators like eotaxin and IL-5. They release major basic protein and eosinophilic cationic protein, which are toxic to epithelial cells and perpetuate tissue damage.

### Mediators of Type I Hypersensitivity
Activated mast cells release two classes of mediators responsible for the clinical signs of allergy:

1. **Preformed (Primary) Mediators** (released immediately from granules):
   *   **[[Histamine]]**: Causes intense vasodilation, increased vascular permeability, and smooth muscle contraction (bronchospasm).
   *   **Proteases**: Cause local tissue damage and generate kinins.
2. **Newly Synthesized (Secondary) Mediators** (lipid-derived and cytokines):
   *   **[[Prostaglandins]]** (e.g., PGD2): Cause intense vasodilation and bronchospasm.
   *   **[[Leukotrienes]]** (e.g., LTC4, LTD4, LTE4): Extremely potent vasoactive and spasmogenic agents (thousands of times more active than histamine in producing bronchospasm and increased vascular permeability).
   *   **Cytokines**: Such as TNF and chemokines, which recruit additional inflammatory cells for the late-phase reaction.

### Phases of the Allergic Reaction
Many local Type I hypersensitivity reactions manifest in two distinct phases.

> [!warning] Diagram Alert
> graph showing the kinetics of the immediate vascular and smooth muscle reaction followed by the late-phase inflammatory reaction

| Phase | Time of Onset | Key Pathological Features | Primary Mediators |
| :--- | :--- | :--- | :--- |
| **Immediate Reaction** | 5-30 minutes after exposure | Vasodilation, vascular congestion, [[edema]], smooth muscle spasm | Histamine, Leukotrienes, Prostaglandins |
| **Late-Phase Reaction** | 2 to 24 hours later | Inflammatory infiltrate rich in eosinophils, [[Leukocyte Classification#Neutrophils\|neutrophils]], and T cells; mucosal damage | Cytokines, [[Chemokines]], Major basic protein |

### Clinical Manifestations
Type I hypersensitivity reactions can be classified based on the extent and route of allergen exposure.

*   **Localized Reactions (Atopy)**: Usually occur at the portal of entry of the allergen.
    *   *Skin*: [[Urticaria]] (hives), [[atopic dermatitis]] (eczema), [[angioedema]].
    *   *Respiratory Tract*: [[Allergic rhinitis]] (hay fever), [[bronchial asthma]].
    *   *Gastrointestinal Tract*: Allergic gastroenteritis (food allergies).
*   **Systemic Reactions ([[Anaphylaxis]])**: Occurs when an allergen (e.g., bee venom, penicillin, peanuts) is introduced systemically, often parenterally or via digestion.
    *   *Symptoms*: Itching, erythema, laryngeal edema, pulmonary bronchoconstriction, vomiting, abdominal cramps, diarrhea, and severe [[Postural Hypotension|hypotension]] (anaphylactic shock) which can be fatal within minutes.

> **Mnemonic for Hypersensitivity Reactions:**
> **ABCD**
> **A** - **A**naphylactic / **A**llergic / **A**topic (Type I hypersensitivity)
> **B** - Anti**B**ody-mediated (Type II)
> **C** - Immune **C**omplex-mediated (Type III)
> **D** - **D**elayed / Cell-mediated (Type IV)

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
