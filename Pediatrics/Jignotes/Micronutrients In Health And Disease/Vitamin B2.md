---
status: pending
tags: []
subject: Pediatrics
topic: Micronutrients In Health And Disease
up: 93
---

# Vitamin B2

### Vitamin B2 ([[Vitamin B2|Riboflavin]])

#### Biochemistry and Physiological Functions
Riboflavin is an essential, water-soluble vitamin that plays a vital role in cellular respiration and energy metabolism.
*   **Active Coenzymes:** It is a key constituent of two major coenzymes involved in Oxidation-reduction reactions:
    *   Flavin adenine dinucleotide (FAD)
    *   Flavin mononucleotide (FMN)
*   **Enzymatic Role:** A number of redox enzymes depend on flavin coenzymes for their function, most notably [[Glutathione reductase]] and Xanthine oxidase. 

#### Dietary Sources and Stability
*   **Sources:** Readily available in [[Milk]], milk products, eggs, liver, kidney, meat, whole-grain or fortified cereals, wheat, and green leafy vegetables.
*   **Stability Characteristics:** 
    *   **Heat and Oxidation:** Highly resistant to heating and oxidation; it is *not* destroyed by standard pasteurization processes.
    *   **Light Sensitivity:** Highly unstable when exposed to [[Radiation Carcinogenesis|Ultraviolet light]] (UV). Up to 70% of the riboflavin content in milk can be degraded after just 4 hours of sunlight exposure.

#### Recommended Daily Requirements
The required intake of Vitamin B2 is proportional to the total daily energy intake.
*   **Infants:** 0.3 - 0.4 mg per 1,000 kcal.
*   **Children:** 0.5 - 1.2 mg per 1,000 kcal (typically around 0.6 mg per 1,000 kcal).
*   **General RDA (Age-independent average):** 0.5 - 1.5 mg/day.

#### Etiology of Deficiency 
Isolated Riboflavin deficiency is uncommon and typically occurs in conjunction with other B-complex deficiencies or protein-energy malnutrition. It generally takes 1 to 2 months of deficient intake to manifest clinically. 
*   **Decreased Intake:** Deficient diets lacking dairy, meat, and vegetables.
*   **Malabsorption Syndromes:** Conditions altering intestinal absorption.
*   **Hepatic Disease:** Impaired metabolism seen in Biliary atresia and Chronic hepatitis.
*   **Iatrogenic:** [[Phototherapy]] used for the treatment of Neonatal hyperbilirubinemia causes the rapid degradation of riboflavin, leading to iatrogenic deficiency.

#### Clinical Manifestations (Ariboflavinosis)
The clinical signs primarily involve the mucocutaneous surfaces, the eyes, and the hematopoietic system.

| System Involved | Clinical Signs and Symptoms |
| :--- | :--- |
| **Oral / Mucosal** | **Cheilosis**: Pallor, thinning, and maceration of the skin at the angles of the mouth that extends laterally.<br>**Angular stomatitis**: Fissuring and inflammation at the corners of the mouth.<br>**Glossitis**: Tongue loses its papillae, becoming smooth, swollen, and reddened (magenta tongue). |
| **Ocular** | **Photophobia** and increased lacrimation.<br>**[[Conjunctivitis]]** and conjunctival suffusion.<br>**[[Keratitis]]**.<br>**Corneal neovascularization**: Proliferation of blood vessels onto the cornea. |
| **Dermatological** | **[[Seborrheic dermatitis]]**: Particularly prominent around the nasolabial folds and forehead. |
| **Hematological** | **[[Normochromic normocytic anemia]]**: Occurs secondary to Bone marrow hypoplasia (driven by impaired erythropoiesis). |

> **Mnemonic for Riboflavin Deficiency (The 2 C's, 2 S's, and a G):**
> *   **C**heilosis / **C**orneal vascularization
> *   **S**tomatitis / **S**eborrheic dermatitis
> *   **G**lossitis

> [!warning] Diagram Alert
> Flowchart illustrating the clinical progression of Vitamin B2 deficiency from early mucocutaneous signs (Cheilosis/Stomatitis) to late ocular (Corneal neovascularization) and hematological signs (Normochromic normocytic anemia)

#### Diagnosis
Diagnosis is primarily clinical but can be confirmed through laboratory testing if necessary:
*   **Enzyme Assay (Gold Standard):** Measuring the activity of Glutathione reductase in erythrocytes. Activity is significantly reduced in deficient states.
*   **Urinalysis:** Urinary riboflavin excretion dropping to less than 30 mg per day indicates a severe deficiency state.

#### Treatment and Management
*   **Standard Oral Therapy:** 3 to 10 mg of oral Riboflavin daily for several weeks leads to rapid resolution of symptoms, including the regression of corneal lesions.
*   **Infant Therapy:** Infants usually respond well to lower doses of 1 mg daily.
*   **Parenteral Therapy:** In cases of severe malabsorption or inability to tolerate oral medications, intramuscular injection of 2 mg given three times a day can be administered until clinical improvement is observed.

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
