---
status: pending
tags: []
subject: Pathology
topic: Diseases Of The Immune System
up: 138
---

# Innate Immunity

**Innate immunity** (also known as natural immunity) is the initial, non-specific immune response of the body. It acts as the first line of defense against invading `microbes and foreign substances, providing an immediate response with limited specificity. Despite its generalized nature, it is a critical component of the `immune system, and defects within it often result in major pathological consequences.

#### Characteristics of Innate Immunity

- **Speed of Onset**: Immediate response (minutes to hours).
- **Specificity**: Limited; recognizes shared microbial structures rather than highly specific antigens.
- **Memory**: Lacks immunologic memory.
- **Primary Purpose**: To eliminate pathogens and clear necrotic debris by initiating [[acute inflammation]].

> [!warning] Diagram Alert
> Flowchart illustrating the rapid onset of innate immunity transitioning into the delayed, specific adaptive immune response

#### Components of Innate Immunity

The innate immune system relies on a combination of cellular effectors, biochemical cascades, and physical/chemical barriers.

| Component Type                   | Specific Elements                                                                                                                                                                                   |
| :------------------------------- | :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Cellular Elements**            | [[Leukocyte Classification#Neutrophils\|Neutrophils]], [[Macrophages]], [[Natural killer cells]] (NK cells), [[Dendritic cells]], [[Basophils]], [[Eosinophil Structure and Function\|Eosinophils]] |
| **Soluble/Protein Elements**     | [[Complement system]]                                                                                                                                                                               |
| **Physical & Chemical Barriers** | Stomach acid, `acidic vaginal secretions, [[spermine]] and `zinc in semen, ciliary action of nasal hair, urine, and tears                                                                       |

#### Cellular Receptors in Innate Immunity

Cells of the innate immune system (such as `macrophages` and `dendritic cells`) utilize **pattern recognition receptors** to detect microbes and cellular damage. These receptors recognize two main types of molecular patterns:

1.  **Pathogen-associated molecular patterns (PAMPs)**: Shared structures produced by infectious microbes.
2.  **Damage-associated molecular patterns (DAMPs)**: Substances released from necrotic or damaged cells.

##### 1. Toll-Like Receptors (TLRs)

- **Location**: Present on the plasma membrane and in endosomes of `macrophages` and `dendritic cells`.
- **Function**: They recognize various PAMPs. For example, `CD14 (a TLR on macrophages) specifically recognizes `lipopolysaccharide (LPS) present on the outer membrane of Gram-negative bacteria.
- **Mechanism**: TLR activation leads to the upregulation of **NF-κB**, a major nuclear transcription factor. `NF-κB` activates immune response genes, leading to the production of multiple immune mediators and cytokines (e.g., `type I interferons for antiviral defense).
- **Pathology Correlation**: Inherited loss-of-function mutations affecting TLRs and their signaling pathways result in rare but serious immunodeficiency syndromes.

##### 2. NOD-Like Receptors (NLRs) and the Inflammasome

- **Location**: Cytosolic receptors (named after the founding member, NOD-2).
- **Function**: They recognize a wide variety of DAMPs, including [[Uric Acid Synthesis Inhibitors|uric acid]] (from DNA breakdown), extracellular [[adenosine triphosphate]] (ATP) from damaged mitochondria, and loss of intracellular K+ ions.
- **The Inflammasome**:
  - When NLRs detect danger signals, they assemble into a multiprotein cytosolic complex called the **inflammasome**.
  - The inflammasome activates the enzyme **caspase-1**.
  - Active `caspase-1` cleaves the precursor form of [[Cytokines|interleukin-1]] (pro-IL-1) into biologically active IL-1.
  - **IL-1** acts as a potent mediator of inflammation, recruiting [[Functions of Blood|leukocytes]] and inducing [[fever]].

> [!warning] Diagram Alert
> Illustration of the Inflammasome complex showing the sensor protein (NLRP-3), adapter, and caspase-1 converting pro-IL-1 to active IL-1

#### Activation of Adaptive Immunity

A critical function of the innate immune system is to serve as the trigger for [[adaptive immunity]].

- **Signal 1 vs. Signal 2**: While naive T-cells recognize specific antigens via their receptors (Signal 1), they require a second signal to activate.
- During the innate immune response, microbes or [[adjuvants]] (microbial mimics) activate [[Antigen Presenting Cells|antigen-presenting cells]].
- These cells express **costimulators** such as the `B7 proteins (`CD80 and `CD86) on their surface.
- The `B7 proteins` bind to the **CD28 receptor** on naive T cells, providing the required **Signal 2**.
- This ensures that the adaptive immune response is explicitly mounted against pathogenic microbes and not harmless environmental substances.

#### Pathological Correlations

**1. Autoinflammatory Syndromes**
Gain-of-function mutations in NLR genes and related inflammasome proteins lead to spontaneous IL-1 production, causing rare periodic fever syndromes called autoinflammatory syndromes. These are successfully treated with `IL-1 antagonists.

**2. Inflammasome-Mediated Diseases**
The inflammasome pathway is implicated in several common inflammatory reactions:

- **[[Gout and Hyperuricemia|Gout]]**: Reacts to `urate crystals.
- **[[Atherosclerosis]]**: Reacts to `cholesterol crystals.
- **Type 2 diabetes** (obesity-associated): Reacts to [[lipids]].
- **[[Alzheimer's Disease|Alzheimer disease]]**: Reacts to amyloid deposits in the brain.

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
