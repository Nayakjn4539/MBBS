---
status: pending
tags: []
subject: Biochemistry
topic: Metabolic Pathways Of Glucose
up: 315
---

# Oxidative phases of the Hexose Monophosphate Shunt

### Oxidative Phase of the Hexose Monophosphate (HMP) Shunt

The [[Hexose Monophosphate Shunt]] (also known as the [[Energetics of HMP Shunt Pathway|Pentose Phosphate Pathway]] or Phosphogluconate Pathway) is a critical alternative route for the metabolism of Glucose 6-phosphate. The pathway is divided into an oxidative phase and a non-oxidative phase. 

**Key Characteristics of the Oxidative Phase:**
*   **Location:** Occurs entirely within the [[Cytoplasm]]. 
*   **Highly Active Tissues:** Tissues heavily dependent on this phase include the Liver, Adipose tissue, [[Adrenal cortex]], [[Red Cells|Erythrocytes]] (RBCs), Lactating mammary glands, and Gonads.
*   **Nature:** The reactions in the oxidative phase are completely **irreversible**.

> [!warning] Diagram Alert
> flowchart showing the step-by-step conversion of glucose 6-phosphate to ribulose 5-phosphate, including the generation of NADPH and CO2, and the enzymes G6PD, lactonase, and 6-phosphogluconate dehydrogenase

#### Reactions of the Oxidative Phase

The oxidative phase breaks down the hexose sugar one carbon at a time, occurring in three sequential steps:

1. **First Oxidation (Dehydrogenation):** 
   Glucose 6-phosphate is oxidized to 6-phosphoglucono-delta-lactone. 
   *   **Enzyme:** [[Glucose-6-phosphate dehydrogenase]] (G6PD). This is the rate-limiting and committed step of the pathway.
   *   **Cofactors:** Requires NADP+ as the electron acceptor and Mg2+.
   *   **Product:** Generates the first molecule of [[NADPH]] + H+.

2. **Hydrolysis:** 
   The unstable 6-phosphoglucono-delta-lactone undergoes hydrolysis to form 6-phosphogluconate.
   *   **Enzyme:** Gluconolactone hydrolase (commonly known as Lactonase).
   *   **Cofactors:** Requires H2O.

3. **Second Oxidation and Decarboxylation:**
   6-phosphogluconate undergoes oxidative decarboxylation to form the 5-carbon sugar Ribulose 5-phosphate.
   *   **Enzyme:** 6-phosphogluconate dehydrogenase.
   *   **Cofactors:** Requires NADP+ and Mg2+.
   *   **Products:** Generates the second molecule of NADPH + H+ and releases one molecule of [[Carbon Dioxide Transport in Blood|Carbon dioxide]] (CO2).

**Net Yield per molecule of Glucose 6-Phosphate:**
| Substrate Consumed | Products Generated |
| :--- | :--- |
| 1 Glucose 6-phosphate | 1 Ribulose 5-phosphate |
| 2 NADP+ | 2 NADPH + 2 H+ |
| 1 H2O | 1 Carbon dioxide |

*Note: No ATP is consumed or produced directly during the HMP shunt.*

#### Regulation of the Oxidative Phase

*   **Feedback Inhibition:** The rate-limiting enzyme, Glucose-6-phosphate dehydrogenase, is strongly inhibited by high cellular concentrations of NADPH (a low NADP+/NADPH ratio).
*   **Hormonal Induction:** [[Insulin]] induces the transcription of the gene for G6PD, strongly increasing the activity of the pathway in the well-fed state.

#### Biological Significance of NADPH Produced

The primary physiological purpose of the oxidative phase is the generation of NADPH, which serves as an essential biochemical reducing agent. 

*Mnemonic to remember NADPH functions: **"CRAND"***
*   **C** - **Cytochrome P450**: Provides reducing equivalents to the Cytochrome P450 monooxygenase system for the detoxification of drugs and xenobiotics.
*   **R** - **Respiratory Burst**: Used by NADPH oxidase in phagocytes (neutrophils and macrophages) to produce superoxide radicals for destroying invading bacteria.
*   **A** - **Antioxidant Defense**: Essential for maintaining a supply of Reduced glutathione (GSH) via the enzyme [[Glutathione reductase]]. GSH neutralizes [[Hydrogen Peroxide as Disinfectant|Hydrogen peroxide]] and protects cells (especially Erythrocytes) from free radical damage and lipid peroxidation.
*   **N** - **Nitric Oxide**: Required by Nitric oxide synthase to produce [[Nitric oxide]] (a potent vasodilator and neurotransmitter) from arginine.
*   **D** - **De novo Biosynthesis**: Crucial for reductive anabolic pathways, including the synthesis of [[Fatty acids]], [[Cholesterol]], and [[Steroid hormones]].

#### Clinical Correlation: G6PD Deficiency

*   **Pathophysiology:** [[Glucose-6-Phosphate dehydrogenase Deficiency|G6PD deficiency]] is the most common inherited enzyme defect, inherited as an X-linked recessive trait. The defect severely impairs NADPH generation.
*   **Organ Specificity:** Erythrocytes are exceptionally vulnerable because they lack mitochondria and rely exclusively on the HMP Shunt for NADPH to keep [[Glutathione]] in a reduced state.
*   **Clinical Presentation:** Patients are generally asymptomatic until exposed to oxidative stress. Triggers include antimalarial drugs (e.g., [[Primaquine]]), [[Sulfonamides]], severe infections, or ingestion of Fava beans (Favism). This triggers severe [[Auto-immune hemolytic anemia|Hemolytic anemia]] and neonatal jaundice.
*   **Histology:** Peripheral blood smears typically show Bite cells and precipitated denatured hemoglobin known as Heinz bodies.
*   **Evolutionary Advantage:** Heterozygous carriers possess a selective resistance against [[Malaria]] caused by *Plasmodium falciparum*.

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
