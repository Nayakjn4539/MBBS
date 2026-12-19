---
status: pending
tags: []
subject: Biochemistry
topic: Minerals
up: 689
---

# Cobalt

### Cobalt (Co): An Essential Trace Mineral

Cobalt is an essential trace element (micromineral) that is biologically indispensable for humans exclusively due to its role as the central metal ion in [[Vitamin B12]] (cobalamin).

> [!warning] Diagram Alert
> Chemical structure of the corrin ring showing the central cobalt atom in Vitamin B12

#### Chemistry and Structure
*   **Structural Core:** Cobalt is located at the center of the corrin ring of the Vitamin B12 molecule. 
*   **Bonds:** The cobalt atom is held by four coordination bonds with the nitrogen atoms of the pyrrole groups. 
*   **Oxidation States:** Within the biological system, the cobalt ion undergoes successive reductions during coenzyme formation, existing in trivalent (Co3+), divalent (Co2+), and monovalent (Co+) states. 

#### Dietary Sources and Daily Requirements
*   **Sources:** Cobalt is found almost exclusively in foods of animal origin, such as liver, pancreas, meat, and dairy products. It is notably absent in vegetables.
*   **Requirement:** A specific Recommended Dietary Allowance (RDA) for elemental cobalt alone is not rigidly established, but a normal average diet contains 5 to 8 Î¼g/day, which is well above the requirement to support Vitamin B12 synthesis and utilization. 

#### Absorption, Storage, and Excretion
*   **Absorption:** While inorganic cobalt is poorly absorbed, about 70% to 80% of dietary cobalt incorporated into Vitamin B12 is readily absorbed from the intestine.
*   **Storage:** It is stored primarily in the liver as Vitamin B12, with only trace amounts found in other tissues.
*   **Excretion:** Approximately 65% of ingested cobalt is excreted completely through the kidneys into the urine, with the remainder being excreted via the [[bile]].

#### Biochemical Functions
The only known physiological function of cobalt in the human body is as an integral component of Vitamin B12. Through this vitamin, it facilitates several critical pathways:
1.  **Formation of Cobamide Coenzymes:** Cobalt undergoes successive reduction steps (Co3+ â†’ Co2+ â†’ Co+) catalyzed by the enzyme B12 reductase, requiring [[NADH]] and FAD. The reduced Co+ reacts with ATP to form Adenosylcobalamin.
2.  **Erythropoiesis:** It is essential for the normal function of the bone marrow, specifically for the development and maturation of [[Red Cells|erythrocytes]].
3.  **Key Enzymatic Reactions:** As part of Vitamin B12, cobalt is indirectly required for the remethylation of [[One-Carbon Metabolism|homocysteine]] to [[methionine]] (via Methylcobalamin) and the isomerization of [[One-Carbon Metabolism\|methylmalonyl-CoA]] to succinyl-CoA (via Adenosylcobalamin).

#### Deficiency Manifestations
A deficiency in cobalt triggers the exact same signs and symptoms as a [[Vitamin B12 deficiency]]. 
*   **Hematological:** Leads to macrocytic anemia, [[megaloblastic anemia]], and [[pernicious anemia]] (often due to lack of intrinsic factor).
*   **Neurological:** Subacute combined degeneration of the spinal cord, leading to peripheral neuropathy, numbness, and mental confusion (associated with impaired myelination).

#### Toxicity and Excess
Excessive intake or accumulation of cobalt can be highly toxic:
*   **Hematological:** An excess of cobalt stimulates overproduction of red blood cells, leading to [[polycythemia]].
*   **Systemic toxicity:** Overexposure may result in severe gastrointestinal distress, as well as significant neurologic dysfunction and cardiac dysfunction (such as cardiomyopathy).

#### Summary Profile of Cobalt

| Feature | Details |
| :--- | :--- |
| **Category** | Trace element (Micromineral) |
| **Daily Requirement** | 5-8 Î¼g/day |
| **Active Compound** | Vitamin B12 (Cobalamin) |
| **Primary Storage** | Liver |
| **Deficiency Disease** | Macrocytic anemia, Pernicious anemia |
| **Toxicity Signs** | Polycythemia, cardiomyopathy |

*Mnemonic to remember the core facts about Cobalt:*
**COBALT**
**C** - **C**orrin ring component 
**O** - **O**nly from animal sources 
**B** - **B**12 is its active form 
**A** - **A**nemia (macrocytic/pernicious) if deficient 
**L** - **L**iver storage 
**T** - **T**oxicity leads to polycythemia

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
