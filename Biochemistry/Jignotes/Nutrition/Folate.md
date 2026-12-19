---
status: pending
tags: []
subject: Biochemistry
topic: Nutrition
up: 675
---


# Folate (Vitamin B9)

### Chemistry and Active Form
[[Folic Acid|Folic acid]] derives its name from the Latin word *folium*, meaning leaf, because it is abundantly found in green vegetables. 
*   **Structure:** The folic acid molecule consists of three major components: a pteridine ring, p-aminobenzoic acid (PABA), and a [[glutamic acid]] residue. 
*   **Active Coenzyme:** The functional and active form of the vitamin is Tetrahydrofolic acid (THFA or H4folate). 
*   **Activation:** Folic acid is first reduced to dihydrofolate (DHF) and then to Tetrahydrofolic acid by the enzyme dihydrofolate reductase, a process that requires [[NADPH]] as a hydrogen donor.

> [!warning] Diagram Alert
> Structure of Folic Acid and its sequential reduction to Tetrahydrofolic acid by Dihydrofolate reductase

### Absorption, Transport, and Storage
*   **Absorption:** Folic acid is readily absorbed in the upper part of the jejunum. Dietary folates primarily exist as polyglutamates, which are cleaved to monoglutamates by intestinal enzymes before absorption.
*   **Transport:** Once in the bloodstream, it is transported by specific beta globulins.
*   **Storage:** Unlike [[Vitamin B12]], folic acid is not stored in large quantities in tissues, meaning continuous dietary replenishment is required.

### Dietary Sources and Required Daily Allowance (RDA)
Folic acid is widely distributed in both plant and animal foods, though it is highly susceptible to destruction by cooking.

| Population Group | Recommended Daily Allowance (RDA) |
| :--- | :--- |
| **Normal Adults** | 200 Âµg/day |
| **Pregnancy** | 400 Âµg/day (to prevent birth defects), |
| **Lactation** | 300 Âµg/day |

*   **Rich Sources:** Green leafy vegetables, [[yeast]], and liver.
*   **Moderate Sources:** Cereals, pulses, oil seeds, and egg.
*   **Poor Sources:** [[Milk]] is notably a poor source of folic acid.

### Coenzyme Functions: One-Carbon Metabolism
Tetrahydrofolic acid acts as a primary carrier for various **one-carbon groups** (compounds containing a single carbon atom) and facilitates their transfer in crucial biosynthetic pathways. 

These one-carbon units include:
1.  **Formyl** (-CHO)
2.  **Formimino** (-CH=NH)
3.  **Methenyl** (-CH=)
4.  **Methylene** (-CH2-)
5.  **Hydroxymethyl** (-CH2OH)
6.  **Methyl** (-CH3)

**Key Metabolic Reactions Involving THFA:**
*   **Nucleic Acid Synthesis:** THFA is essential for the synthesis of purines (incorporating carbon atoms 2 and 8 into the purine ring) and pyrimidines (specifically the conversion of deoxyuridylate (dUMP) to thymidylate (TMP) by thymidylate synthase). This makes folate vital for cell division and [[DNA Replication|DNA synthesis]].
*   **Amino Acid Metabolism:**
    *   **Serine to Glycine:** Converts [[serine]] to [[glycine]] while forming N5,N10-methylene THFA.
    *   **Histidine Catabolism:** [[Histidine]] degrades to formiminoglutamate (FIGLU). THFA accepts the formimino group to become N5-formimino THFA.
    *   **Homocysteine Remethylation:** N5-methyl THFA provides the methyl group to convert [[One-Carbon Metabolism|homocysteine]] into [[methionine]], a reaction that strictly requires Vitamin B12.

### Folate Deficiency
Because it is not stored efficiently, folate deficiency is one of the most common vitamin deficiencies, particularly affecting pregnant women and chronic alcoholics.

#### Clinical Manifestations
1.  **[[Megaloblastic Anemia]] / Macrocytic Anemia:** Due to impaired DNA synthesis, red blood cell precursors cannot divide properly, leading to the release of abnormally large, immature [[Red Cells|erythrocytes]] (megaloblasts) into the circulation. This is accompanied by [[leukopenia]] and [[Drug Induced Thrombocytopenia\|thrombocytopenia]].
2.  **[[Neural Tube Defects]] (NTDs):** Deficiency during early pregnancy heavily increases the risk of severe fetal central nervous system defects such as spina bifida and [[anencephaly]]. Pre-conceptional supplementation is critical.
3.  **Hyperhomocysteinemia:** A block in the conversion of homocysteine to methionine elevates serum homocysteine, serving as an independent risk factor for coronary artery disease, [[Stroke and Rheumatic Heart Disease|stroke]], and deep vein thrombosis. 

#### The Folate Trap (Methyl Trap Hypothesis)
*   The remethylation of homocysteine to methionine strictly depends on both Tetrahydrofolate and Vitamin B12.
*   When Vitamin B12 is deficient, the N5-methyl THFA cannot transfer its methyl group.
*   Consequently, the body's entire folate pool becomes irreversibly "trapped" in the N5-methyl THFA form.
*   This results in functional folate starvation, halting DNA synthesis and causing megaloblastic anemia even if dietary folate is adequate.

### Diagnostic Assessment of Folate Status
*   **[[FIGLU Excretion Test]] (Histidine Load Test):** In folate deficiency, the body cannot process the formiminoglutamate (FIGLU) produced from histidine breakdown. Administering a histidine load leads to heavily elevated FIGLU excretion in the urine.
*   **AICAR Excretion:** A block in purine synthesis leads to the accumulation and urinary excretion of aminoimidazole carboxamide ribonucleotide (AICAR).
*   **Blood Profiling:** Low serum folate, low RBC folate, and a peripheral smear revealing macrocytes and hypersegmented neutrophils.

### Folate Antagonists (Inhibitors)
Certain pharmaceutical drugs act by competitively inhibiting folate metabolism, making them highly effective as antibiotics and chemotherapeutic agents. 

*   **[[Sulfonamides]]:** Structural analogs of PABA that competitively inhibit the bacterial synthesis of folic acid.
*   **[[Methotrexate]] (Amethopterin) & Aminopterin:** Powerful anticancer drugs that competitively inhibit dihydrofolate reductase, halting DNA synthesis in rapidly dividing cancer cells.
*   **[[Trimethoprim]] & [[Pyrimethamine]]:** Bind and inhibit bacterial and protozoal dihydrofolate reductase, respectively, and are used as antibacterial and antimalarial drugs.

> **Mnemonic: "M-A-S-T-P" limits Folate!** 
> **M**ethotrexate, **A**minopterin, **S**ulfonamides, **T**rimethoprim, **P**yrimethamine all trap or stop folate pathways, halting cellular division!

### Toxicity
Folate toxicity is rare as it is a water-soluble vitamin. However, high doses of folic acid (> 1 mg/day) can be dangerous because they can mask an underlying [[Vitamin B12 deficiency]]. The supplemental folate bypasses the Folate Trap and corrects the megaloblastic anemia, but the irreversible neurological damage caused by B12 deficiency continues to progress silently.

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
