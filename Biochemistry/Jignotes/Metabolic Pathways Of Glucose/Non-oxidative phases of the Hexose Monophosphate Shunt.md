---
status: pending
tags: []
subject: Biochemistry
topic: Metabolic Pathways Of Glucose
up: 316
---

# Non-oxidative phases of the Hexose Monophosphate Shunt

### Non-Oxidative Phase of the Hexose Monophosphate Shunt

The non-oxidative phase of the [[Hexose Monophosphate Shunt]] (also known as the [[Energetics of HMP Shunt Pathway|Pentose Phosphate Pathway]]) is a series of reversible reactions that occur in the [[cytoplasm]]. This phase is responsible for interconverting pentose phosphates into intermediate metabolites of [[glycolysis]], specifically Fructose 6-phosphate and Glyceraldehyde 3-phosphate. 

Unlike the oxidative phase, the non-oxidative phase does not generate [[NADPH]] or utilize [[Adenosine Triphosphate|ATP]]. Instead, it primarily generates pentose sugars (such as Ribose 5-phosphate) essential for nucleic acid synthesis in rapidly dividing cells, or recycles excess pentoses back into mainstream glucose metabolism.

#### Key Enzymes of the Non-Oxidative Phase
The phase heavily relies on two major classes of carbon-transferring enzymes:
*   **Transketolase:** Catalyzes the transfer of a 2-carbon unit from a ketose donor to an aldose acceptor. This enzyme strictly requires thiamine pyrophosphate (TPP) as a coenzyme. 
*   **Transaldolase:** Catalyzes the transfer of a 3-carbon unit from a ketose donor to an aldose acceptor. It does *not* require a coenzyme.

*Mnemonic:* **T**rans**K**etolase = **T**wo **K**arbons (transfers 2 carbons); **T**rans**A**ldolase = **T**hree **A**toms (transfers 3 carbons).

#### Sequence of Biochemical Reactions
The non-oxidative phase involves a series of epimerizations, isomerizations, and carbon transfers:

**1. Isomerization and Epimerization of Ribulose 5-phosphate**
The product of the oxidative phase, Ribulose 5-phosphate, acts as the starting substrate for two parallel reactions:
*   **Phosphopentose isomerase** converts Ribulose 5-phosphate into Ribose 5-phosphate (an aldopentose).
*   **Phosphopentose epimerase** converts Ribulose 5-phosphate into Xylulose 5-phosphate (a ketopentose).

**2. First Transketolase Reaction**
*   **Enzyme:** Transketolase (requires TPP)
*   **Process:** Transfers a 2-carbon unit from Xylulose 5-phosphate (5C) to Ribose 5-phosphate (5C).
*   **Products:** Yields a 7-carbon sugar, Sedoheptulose 7-phosphate, and a 3-carbon sugar, Glyceraldehyde 3-phosphate.

**3. Transaldolase Reaction**
*   **Enzyme:** Transaldolase
*   **Process:** Transfers a 3-carbon unit from Sedoheptulose 7-phosphate (7C) to Glyceraldehyde 3-phosphate (3C).
*   **Products:** Yields a 6-carbon sugar, Fructose 6-phosphate (which can enter glycolysis), and a 4-carbon sugar, Erythrose 4-phosphate.

**4. Second Transketolase Reaction**
*   **Enzyme:** Transketolase (requires TPP)
*   **Process:** Transfers a 2-carbon unit from a second molecule of Xylulose 5-phosphate (5C) to Erythrose 4-phosphate (4C).
*   **Products:** Yields another molecule of Fructose 6-phosphate (6C) and a molecule of Glyceraldehyde 3-phosphate (3C).

> [!warning] Diagram Alert
> Flowchart demonstrating the step-by-step carbon transfer reactions of the non-oxidative HMP shunt, depicting Xylulose 5-P and Ribose 5-P converting eventually into Fructose 6-P and Glyceraldehyde 3-P

#### Summary of the Non-Oxidative Reactions

| Donor (Ketose) | Acceptor (Aldose) | Enzyme | Products |
| :--- | :--- | :--- | :--- |
| Xylulose 5-phosphate (5C) | Ribose 5-phosphate (5C) | Transketolase | Sedoheptulose 7-phosphate (7C) + Glyceraldehyde 3-phosphate (3C) |
| Sedoheptulose 7-phosphate (7C) | Glyceraldehyde 3-phosphate (3C) | Transaldolase | Fructose 6-phosphate (6C) + Erythrose 4-phosphate (4C) |
| Xylulose 5-phosphate (5C) | Erythrose 4-phosphate (4C) | Transketolase | Fructose 6-phosphate (6C) + Glyceraldehyde 3-phosphate (3C) |

**Overall Net Stoichiometry of the Phase:**
The net result of the non-oxidative phase is the interconversion of pentoses into hexoses. Specifically, 6 molecules of 5-carbon pentoses (total 30 carbons) are rearranged to regenerate 5 molecules of 6-carbon hexoses (total 30 carbons). 

#### Clinical Correlations

*   **Wernicke-Korsakoff Syndrome:** A neuro-psychiatric genetic disorder strongly associated with chronic alcoholism and characterized by a heavily reduced affinity of transketolase for its coenzyme, thiamine pyrophosphate. When this genetic predisposition is combined with severe [[Vitamin B1|thiamine deficiency]], it completely deranges the transketolation reactions of the HMP shunt, leading to severe memory loss, confusion, and ataxia. 
*   **Diagnostic Assessment of Thiamine Status:** Because transketolase is strictly dependent on thiamine (Vitamin B1), measuring erythrocyte transketolase activity in a patient's red blood cells serves as an excellent clinical biomarker to assess the thiamine status of the body.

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
