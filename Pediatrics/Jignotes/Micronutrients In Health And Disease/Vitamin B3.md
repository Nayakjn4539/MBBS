---
status: pending
tags: []
subject: Pediatrics
topic: Micronutrients In Health And Disease
up: 94
---

# Vitamin B3

### **Biochemistry and Physiology of Vitamin B3 ([[Vitamin B3|Niacin]])**

Vitamin B3, commonly referred to as **Niacin**, encompasses two biologically equivalent compounds: **nicotinic acid** and **nicotinamide**. It plays an indispensable role in maintaining fundamental cellular functions.

*   **Coenzyme Function**: It is a core structural component of the coenzymes **Nicotinamide adenine dinucleotide ([[NAD]])** and **NADP**. These coenzymes are vital for oxidation-reduction reactions and overall cellular respiration.
*   **Endogenous Synthesis**: The human body can synthesize niacin from the [[Amino Acid|essential amino acid]] **[[tryptophan]]**. 
    *   The conversion ratio is relatively inefficient: **60 mg of tryptophan** is required to yield **1 mg of niacin**. Therefore, a diet must contain large amounts of tryptophan to meet niacin needs purely through synthesis.
*   **Stability**: The vitamin is highly resistant to destruction by heating.

---

### **Dietary Sources and Dietary Risks**

*   **Rich Sources**: [[Milk]], eggs, meat, legumes, peanuts, and cereals.
*   **High-Risk Diets**:
    *   **Maize (Corn) Diets**: Populations depending on maize-based diets are at a high risk for niacin deficiency. The niacin present in maize is in a bound form (niacytin) and is not easily absorbed by the gastrointestinal tract. Furthermore, maize is a poor source of tryptophan.
    *   **Millet Diets**: Communities consuming a staple diet of millet (which has a high [[leucine]] content) also experience a higher incidence of niacin deficiency.
    *   **Milling**: Significant amounts of niacin are lost during the grain milling process.

---

### **Recommended Daily Allowance (RDA)**

Requirements are often expressed in terms of **niacin equivalents (NE)**, where 1 NE = 1 mg of niacin = 60 mg of tryptophan. The requirement is intimately tied to energy expenditure, generally recommended as **6.6 mg per 1000 kcal**. 

| Age Group | Daily RDA Requirement |
| :--- | :--- |
| **< 1 year** | 2-4 mg |
| **1-3 years** | 6 mg |
| **4-8 years** | 8 mg |
| **9-13 years** | 12 mg |
| **> 13 years / Adolescents** | 15-16 mg |

---

### **Vitamin B3 Deficiency: Pellagra**

Severe deficiency of niacin results in a clinical syndrome known as **Pellagra**. 

*Mnemonic for Pellagra (The 3 Ds):* 
**D**ermatitis, **D**iarrhea, **D**ementia. (If left untreated, it can lead to a 4th D: **D**eath).

#### **Clinical Features**
*   **Dermatitis**: A characteristic light-sensitive dermatitis appears on sun-exposed areas. 
    *   It begins with erythema that can progress to blistering and desquamation of the skin.
    *   As it heals, the skin develops a characteristic hyperpigmented appearance.
    *   **Casal's necklace**: A classic, well-demarcated hyperpigmented rash localized around the neck.
*   **[[Acute Diarrhoeal Diseases|Diarrhea]] (Gastrointestinal signs)**: Patients often present with anorexia (loss of appetite), accompanied by glossitis (inflammation of the tongue) and stomatitis (inflammation of the mouth) which causes poor feeding. Diarrhea may be present but is sometimes less obvious in children than in adults.
*   **Dementia (Neurological signs)**: The child may become apathetic, disinterested, and exhibit mental confusion. Like diarrhea, frank dementia is less prominently observed in the pediatric age group compared to adults.

> [!warning] Diagram Alert
> flowchart showing the clinical progression of pellagra from initial dietary deficiency of tryptophan/niacin to the systemic manifestation of the 3 Ds

---

### **Diagnosis**

The diagnosis of pellagra is primarily clinical, but can be supported by laboratory tests:
*   Measurement of **blood nicotinamide nucleotides**.
*   Measurement of the urinary excretion of **niacin metabolites**.
*(Note: Neither of these laboratory tests is considered wholly satisfactory, making clinical suspicion paramount)*

---

### **Treatment and Management**

*   **Therapeutic Dosage**: The treatment requires massive oral replacement, typically about 10 times the RDA. The usual dosage is **50-300 mg/day orally**. 
*   **Side Effects of Therapy**: Caution must be taken with high-dose therapy as it can induce marked **vasodilatation**, leading to uncomfortable **skin flushing** and burning sensations in the skin.
*   **Co-supplementation**: Because nutritional deficiencies rarely occur in isolation, patients with pellagra almost always have associated deficiencies of other [[Vitamins (Water Soluble - B Complex, C)|B-complex vitamins]]. Comprehensive multivitamin supplementation is required alongside high-dose niacin.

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
