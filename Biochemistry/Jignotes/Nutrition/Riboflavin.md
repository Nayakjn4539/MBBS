---
status: pending
tags: []
subject: Biochemistry
topic: Nutrition
up: 670
---

# Riboflavin

### Overview and Chemistry of Riboflavin

[[Vitamin B2|Riboflavin]], also known as vitamin B2, is a heat-stable, water-soluble vitamin. Historically, it has been referred to by several names based on its source of isolation, including lactoflavin (from milk), hepatoflavin (from liver), and ovoflavin (from eggs). It was also originally isolated as the Warburg's yellow enzyme of cellular respiration.

*   **Chemical Structure:** It is an orange-yellow compound consisting of a heterocyclic parent ring structure known as an isoalloxazine ring attached to a sugar alcohol, D-ribitol.
*   **Antagonists:** Dichlororiboflavin acts as an antagonist by replacing two methyl (-CH3) groups in the riboflavin structure with chlorine atoms. 

> [!warning] Diagram Alert
> Chemical structure of Riboflavin, Flavin mononucleotide (FMN), and Flavin adenine dinucleotide (FAD)

### Active Coenzyme Forms

Riboflavin serves as a precursor for two vital coenzymes involved in cellular metabolism:
1.  **Flavin mononucleotide (FMN)**.
2.  **Flavin adenine dinucleotide (FAD)**.

### Metabolic Functions & Coenzyme Role

FMN and FAD act as essential coenzymes in various oxidation-reduction reactions (H-transfer reactions) throughout the body. They transport hydrogen by the reversible reduction of the coenzyme (accepting two hydrogen atoms) to form dihydro- or leuco-riboflavin. 

**Key Flavoenzymes (Flavoproteins):**

| Coenzyme | Dependent Enzymes / Flavoproteins | Pathway / Function |
| :--- | :--- | :--- |
| **FMN** | L-Amino acid oxidase | Amino acid metabolism |
| | NADH dehydrogenase (Complex I) | [[Electron transport chain]] |
| | Monoamine oxidase | Degradation of neurotransmitters |
| **FAD** | Succinate dehydrogenase (Complex II) | [[Citric acid cycle]] & Electron transport chain |
| | [[Pyruvate dehydrogenase complex]] | Conversion of pyruvate to acetyl-CoA |
| | [[Alpha-ketoglutarate dehydrogenase]] | Citric acid cycle |
| | Acyl-CoA dehydrogenase | Beta-oxidation of fatty acids |
| | Xanthine oxidase | Purine catabolism (Xanthine to Uric Acid) |
| | D-amino acid oxidase | Amino acid metabolism |

> **Mnemonic for FMN-dependent enzymes:** **LNM** 
> **L**-amino acid oxidase, **N**ADH dehydrogenase, **M**onoamine oxidase.

### Nutritional Requirements & Dietary Sources

The requirement for riboflavin is closely related to calorie intake and protein utilization. 

| Group | Recommended Daily Allowance (RDA) |
| :--- | :--- |
| **Adults (Sedentary)** | 1.2 - 1.7 mg/day |
| **Pregnancy** | + 0.2 - 0.4 mg/day (Approx. 1.7 - 2.0 mg/day) |
| **Lactation** | + 0.4 mg/day (Approx. 2.5 mg/day) |
| **Infants** | 0.6 mg/day |
| **Adolescence** | 2.0 - 2.5 mg/day |

*Requirements increase during severe injury, acute illness, hyperthyroidism, and wound healing.*

*   **Rich Sources:** Liver, dried yeast, eggs, kidney, and whole milk.
*   **Good/Moderate Sources:** Fish, whole cereals, legumes (especially germinating seeds), and green leafy vegetables.

### Deficiency Manifestations

Riboflavin deficiency is rarely seen in isolation and usually accompanies other B-complex deficiencies, such as [[Vitamin B3|pellagra]] or [[kwashiorkor]]. It is most commonly observed in individuals with chronic alcoholism.

The clinical presentation is largely confined to the skin, mucous membranes, and eyes:
*   **Oral Lesions:** 
    *   **Cheilosis:** Fissures and cracking at the angles (corners) of the mouth.
    *   **Angular stomatitis:** Inflammation at the corners of the mouth.
    *   **Glossitis:** Inflammation of the tongue, which becomes smooth, swollen, and purplish or **magenta-colored** due to loss of papillary structure.
*   **Skin Lesions:** 
    *   **[[Seborrheic dermatitis]]:** Scaly, greasy desquamation typically affecting the ears, nose, and nasolabial folds.
*   **Ocular Manifestations:** 
    *   **Corneal vascularization:** Proliferation of bulbar conjunctival capillaries (often the earliest sign).
    *   Conjunctivitis, photophobia, lacrimation, burning of the eyes, and potential [[cataract]] formation.
*   **Hematologic Manifestations:** 
    *   [[Normochromic normocytic anemia]] may occur due to impaired erythropoiesis.

> **Mnemonic for Riboflavin Deficiency Symptoms:** **C**heck **M**y **G**lasses & **S**kin
> **C**heilosis
> **M**agenta tongue
> **G**lossitis / **G**lasses (Ocular issues: Corneal vascularization, photophobia)
> **S**eborrheic dermatitis

### Biochemical Assessment & Toxicity

*   **Biochemical Assay:** The most reliable method to assess riboflavin status is measuring **erythrocyte glutathione reductase** activity in freshly lysed red blood cells, both with and without the in vitro addition of FAD. Urinary excretion of riboflavin can also be measured.
*   **Toxicity:** There is no known toxicity associated with excess riboflavin intake because the gastrointestinal tract has a limited absorption capacity for the vitamin.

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
