---
status: pending
tags: []
subject: Biochemistry
topic: Amino Acid Metabolism
up: 483
---
# One-Carbon Metabolism

### Overview of One-Carbon Metabolism

One-carbon metabolism refers to the complex network of biochemical reactions involving the transfer, oxidation, and reduction of single-carbon atoms. These carbon moieties are primarily generated during the catabolism of specific [[amino acids]] and are subsequently utilized in various anabolic pathways to synthesize essential biological molecules such as nucleotides and complex [[lipids]]. 

> [!warning] Diagram Alert
> Flowchart illustrating the generation of one-carbon units from amino acids, their transport via carrier molecules, and their utilization in synthesizing purines, pyrimidines, and methionine

### The One-Carbon Pool

The one-carbon pool consists of single carbon atoms in various oxidation states. It is important to note that carbon dioxide (CO2), which is managed by [[Vitamin B7|biotin]] in carboxylation reactions, is **not** considered a part of this specific one-carbon pool. 

The active one-carbon groups include:
*   **Methyl group** (-CH3)
*   **Methylene group** (-CH2-)
*   **Hydroxymethyl group** (-CH2OH)
*   **Methenyl group** (-CH=)
*   **Formyl group** (-CHO)
*   **Formimino group** (-CH=NH)

### Carriers of One-Carbon Units

To be transferred safely and effectively within the cellular environment, one-carbon units require specific carrier molecules:

1.  **Tetrahydrofolic acid (THFA / THF):** The most versatile carrier, derived from [[Folic Acid|Folic acid]]. It carries one-carbon units attached to its **N5**, **N10**, or bridging both **N5 and N10** nitrogen atoms. 
2.  **[[S-Adenosylmethionine]] (SAM):** The principal methyl donor in the human body, utilized almost exclusively for [[transmethylation reactions]].
3.  **[[Vitamin B12]] (Cobalamin):** Acts as a highly specific carrier that accepts a methyl group from N5-methyl-THF to form methylcobalamin, which then donates the methyl group to [[One-Carbon Metabolism|homocysteine]].

### Generation (Sources) of One-Carbon Units

One-carbon units are primarily donated by the carbon skeletons of specific amino acids during their catabolism. 

| Precursor Amino Acid | Enzyme Involved | Primary One-Carbon Unit Generated |
| :--- | :--- | :--- |
| **[[Serine]]** | Serine hydroxymethyltransferase | N5,N10-Methylene THF |
| **[[Glycine]]** | Glycine cleavage system | N5,N10-Methylene THF |
| **[[Histidine]]** | Glutamate formiminotransferase | N5-Formimino THF |
| **[[Tryptophan]]** | Tryptophan pyrrolase (via formate) | N10-Formyl THF |

*Note:* Serine is the most quantitatively important source of one-carbon units in the body. 

> **Mnemonic for Sources:** 
> **S**ome **G**ood **H**ealthy **T**hings
> (**S**erine, **G**lycine, **H**istidine, **T**ryptophan)

### Utilization (Fates) of One-Carbon Units

The one-carbon groups attached to tetrahydrofolate and S-adenosylmethionine are essential for synthesizing multiple complex biomolecules:

#### 1. Nucleotide Biosynthesis
*   **Purine nucleotides:** The C2 and C8 carbon atoms of the purine ring are directly donated by N10-Formyl THF and N5,N10-Methenyl THF, respectively.
*   **Pyrimidine nucleotides:** N5,N10-Methylene THF donates a methyl group to deoxyuridine monophosphate (dUMP) to synthesize thymidine monophosphate (dTMP), a critical precursor for [[DNA Replication|DNA synthesis]].

#### 2. Amino Acid Synthesis
*   **[[Methionine]]:** Synthesized from homocysteine by receiving a methyl group from N5-Methyl THF via a Vitamin B12-dependent reaction.
*   **Serine:** Can be reversibly synthesized from glycine using a methylene group from N5,N10-Methylene THF.

#### 3. Transmethylation Reactions (via SAM)
Once S-Adenosylmethionine is formed, it donates its methyl group to various acceptors, synthesizing biologically active compounds:
*   Synthesis of **Creatine** (from Guanidinoacetate).
*   Synthesis of **[[Epinephrine]]** (from [[Norepinephrine]]).
*   Synthesis of **Choline** (from Ethanolamine).
*   Synthesis of **[[Melatonin]]** (from [[Serotonin]]).

### Clinical Significance & Pathologies

#### The Folate Trap (THFA Starvation)
The conversion of N5,N10-Methylene THF to N5-Methyl THF is a unidirectional (irreversible) reaction in the body. The only biochemical way for N5-Methyl THF to release its methyl group and regenerate free tetrahydrofolate is the Methionine synthase reaction, which strictly requires Vitamin B12. 

*   In **[[Vitamin B12 deficiency]]**, this reaction is blocked. 
*   As a result, most of the body's intracellular folate becomes irreversibly trapped in the form of N5-Methyl THF.
*   This phenomenon, known as the **Folate trap** or **THFA starvation**, depletes the pool of free tetrahydrofolic acid needed for other reactions, notably DNA synthesis.

#### Associated Clinical Disorders
*   **[[Megaloblastic Anemia]]:** Caused by the impairment of DNA synthesis (due to lack of dTMP and purines from folate trapping), leading to delayed red blood cell maturation and large, fragile erythrocytes.
*   **[[One-Carbon Metabolism\|Homocysteinemia]] / Homocystinuria:** A blockage in the conversion of homocysteine to methionine (due to lack of Vitamin B12 or [[Folate]]) causes homocysteine to accumulate in the blood, severely increasing the risk of [[Cardiovascular Diseases\|cardiovascular disease]] and [[thrombosis]]. 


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
