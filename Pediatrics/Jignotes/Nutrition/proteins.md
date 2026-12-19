---
status: pending
tags: []
subject: Pediatrics
topic: Nutrition
up: 66
---


# Proteins in Nutrition

### Overview
[[Protein|Proteins]] are the second most abundant substance in the human body after water. They are complex organic compounds made up of basic building blocks called [[amino acids]]. As a macronutrient, proteins provide **4 kcal per gram** of energy. 

### Functions of Proteins
*   **Growth and Tissue Repair:** They are fundamentally required for the growth, maintenance, and synthesis of body tissues.
*   **Biochemical Synthesis:** Proteins are essential for the formation of vital body fluids including digestive juices, [[Functional Organization Of The Human Body And Control Of Internal Environment\|hormones]], [[plasma proteins]], [[Enzyme|enzymes]], [[vitamins]], and [[hemoglobin]].
*   **Acid-Base Balance:** They act as buffers to help maintain the acid-base equilibrium within the body.
*   **Energy Source:** They can serve as an alternate source of energy when carbohydrate and fat reserves are insufficient.

### Amino Acids
Amino acids are the basic units of proteins. They are broadly classified based on the body's ability to synthesize them.

#### Essential Amino Acids
These cannot be synthesized by the body and must be continuously supplied through the diet. 
*   **The standard essential amino acids include:** [[Leucine]], [[isoleucine]], [[lysine]], [[methionine]], [[phenylalanine]], [[threonine]], [[tryptophan]], and [[valine]].
*   **Infancy specific:** [[Histidine]] and [[arginine]] are considered essential during infancy because the rate at which the infant's body synthesizes them is inadequate to sustain rapid growth.

*Mnemonic to remember essential amino acids:* **PVT TIM HALL** (Phenylalanine, Valine, Threonine, Tryptophan, Isoleucine, Methionine, Histidine, Arginine, Leucine, Lysine).

#### Non-Essential Amino Acids
These are amino acids that the body can synthesize on its own in sufficient quantities, provided there is an adequate supply of nitrogen.

### Protein Quality and Complementary Action
Food proteins differ in their nutritional quality, which is determined by their amino acid profile and digestibility. 

*   **Reference Protein:** Egg protein has an amino acid pattern that is very similar to normal human tissues. Because of its high nutritive value and ease of quantification, it is taken as the "reference protein" with a biological value of 100%. All other dietary proteins are compared against it using indices like true digestibility, biological value, and net protein utilization.
*   **Animal vs. Plant Proteins:** Generally, animal proteins possess a higher biological value than plant proteins because they contain all essential amino acids in optimal proportions.
*   **Mutual Complementary Effect:** 
    *   **Cereals** (like wheat and rice) are typically deficient in lysine, threonine, or tryptophan.
    *   **Pulses** (legumes) are rich in lysine but are limited in sulfur-containing amino acids, mainly methionine.
    *   When cereals are consumed in combination with pulses (for example, in a dish like *khichdi*), the amino acid deficiency of one is made good by the excess in the other. This significantly optimizes the overall nutritional quality and biological value of the meal.

### Dietary Sources of Protein

| Food Group | Examples and Characteristics |
| :--- | :--- |
| **Animal Sources** | Includes [[milk]], egg, chicken, and fish. These provide high-quality protein. Egg provides high-quality protein but lacks carbohydrates and vitamin C. Fish provides high-quality protein along with omega-3 fatty acids. |
| **Plant Sources** | Includes cereals, pulses, peas, and beans. They provide lower quality protein when eaten individually but are excellent sources of energy and fiber. Phytates present in them can hinder the absorption of iron. |
| **Soyabean** | An excellent vegetarian source of high-quality protein (contains 35% protein, which is twice that of pulses) and fat. |

### Dietary Requirements
*   In a normal balanced diet, approximately **10-12%** of the total daily energy intake should be derived from protein sources. 
*   An intake providing 8% of energy from proteins may be sufficient if the diet contains a higher proportion of animal proteins or high-biological-value proteins.

### Protein Deficiency
Inadequate intake of dietary protein, especially during periods of rapid growth, leads to [[Kwashiorkor|Protein-Energy Malnutrition]] (PEM).

*   **Kwashiorkor:** A severe clinical syndrome of malnutrition resulting primarily from a deficiency of dietary protein, often with a relatively lesser calorie deficit, and usually precipitated by an infection. It typically affects children between 1 to 3 years of age.
    *   **Clinical Features:** 
        *   Presence of pitting [[edema]] (largely due to hypoalbuminemia).
        *   Muscle wasting (which may be hidden by the edema).
        *   Skin changes like flaky paint dermatosis and hair changes (sparse, depigmented, lustrous hair).
        *   Mental changes characterized by marked apathy and irritability.
        *   Enlarged, fatty liver due to impaired fat transport.
*   **Marasmus:** For comparison, marasmus arises from a severe deficiency of both calories and proteins, leading to extreme wasting ("skin and bones" appearance) without edema.

> [!warning] Diagram Alert
> Flowchart depicting the classification of amino acids into essential and non-essential, highlighting the mutual complementary effect of combining cereals and pulses in a vegetarian diet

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
