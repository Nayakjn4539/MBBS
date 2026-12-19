---
status: pending
tags: []
subject: Biochemistry
topic: Nutrition
up: 671
---

# Niacin

### Chemistry and Active Forms of [[Vitamin B3|Niacin]]
Niacin (also known as Vitamin B3, Nicotinic acid, or the Pellagra preventing factor of Goldberger) is a water-soluble vitamin belonging to the B-complex group. In tissues, it is predominantly found in its amide form, Nicotinamide. 

The functionally active coenzyme forms of Niacin are:
1. **NAD+** (Nicotinamide adenine dinucleotide)
2. **NADP+** (Nicotinamide adenine dinucleotide phosphate).

> [!warning] Diagram Alert
> Chemical structure of nicotinic acid converting into its active coenzymes NAD+ and NADP+

### Endogenous Biosynthesis
Unlike most vitamins, Niacin can be endogenously synthesized in the human body from the essential amino acid **[[Tryptophan]]**. 

*   **Conversion Ratio:** It takes **60 mg of tryptophan** to produce **1 mg of niacin**.
*   **Rate-Limiting Enzyme:** The key regulatory enzyme in this pathway is **Quinolinate phosphoribosyl transferase (QPRTase)**.
*   **Cofactor Requirement:** The conversion pathway heavily relies on **[[Vitamin B6]]** (Pyridoxal phosphate); thus, a deficiency in Vitamin B6 can secondarily lead to a Niacin deficiency.

### Biochemical Functions
The primary role of Niacin is to act as a coenzyme in oxidation-reduction (redox) reactions. Over 400 enzymes require NAD+ or NADP+ to accept or donate hydrogen atoms and electrons.

| Coenzyme Form | Primary Metabolic Role | Key Dependent Enzymes |
| :--- | :--- | :--- |
| **NAD+** | Catabolic reactions (energy generation) and [[electron transport chain]] | [[Lactate dehydrogenase]], Glyceraldehyde-3-phosphate dehydrogenase, Pyruvate dehydrogenase, [[Alpha-ketoglutarate dehydrogenase]]. |
| **NADP+** | Anabolic/reductive biosynthesis (e.g., [[Lipogenesis\|fatty acid synthesis]], steroid synthesis) and free radical scavenging | [[Glucose-6-phosphate dehydrogenase]] (HMP shunt), Malic enzyme, Cytoplasmic Isocitrate dehydrogenase. |

*Note: NAD+ also serves as the source of ADP-ribose for the ADP-ribosylation of proteins, which is critical in [[DNA repair mechanisms]].*

### Dietary Sources and Recommended Daily Allowance (RDA)
*   **Sources:** The richest natural sources are dried yeast, rice polishing, liver, peanuts, whole cereals, legumes, meat, and fish. 
*   **Adult RDA:** **15 to 20 mg/day**. 
*   **Pregnancy and Lactation:** Requirements increase during these states (an additional 5 mg/day is required during lactation) due to high metabolic demands.

### Niacin Deficiency: Pellagra
Severe deficiency of Niacin leads to a clinical condition known as **Pellagra** (Italian for "rough skin"). 

#### Clinical Manifestations of Pellagra
The clinical presentation is classically characterized by the "4 D's",:
1. **Dermatitis:** A symmetric, photosensitive erythema primarily affecting sun-exposed areas. A characteristic hyperpigmented rash around the neck is known as **Casal's necklace**.
2. **[[Acute Diarrhoeal Diseases|Diarrhea]]:** Gastrointestinal disturbances including nausea, vomiting, and severe diarrhea (often with blood and mucus) which can lead to malabsorption and weight loss.
3. **Dementia:** Neurological degeneration presenting as irritability, inability to concentrate, memory loss, depressive psychosis, insomnia, and delirium.
4. **Death:** If left untreated, the disease is fatal.

> **Mnemonic for Symptoms of Pellagra:**
> **D**ermatitis, **D**iarrhea, **D**ementia, **D**eath

> [!warning] Diagram Alert
> Patient demonstrating Casal's necklace and bilateral symmetrical photosensitive dermatitis on the extremities

#### Causes of Pellagra and Niacin Deficiency
Pellagra typically occurs when the diet is deficient in both Niacin and Tryptophan. Secondary causes are linked to metabolic derangements of tryptophan:

| Etiology | Pathophysiology |
| :--- | :--- |
| **Maize/Corn-based Diet** | Niacin in corn is present in a bound, unabsorbable form known as **Niacytin**, and corn is inherently deficient in tryptophan. |
| **Sorghum/Jowar-based Diet** | High amounts of the amino acid [[leucine]] in sorghum allosterically inhibit **Quinolinate phosphoribosyl transferase**, blocking endogenous niacin synthesis. |
| **Hartnup Disease** | An autosomal recessive defect in the epithelial transport of neutral amino acids (including tryptophan) in the gut and kidneys, leading to poor absorption and excessive urinary loss. |
| **[[Stomach - Carcinoid Syndrome\|Carcinoid Syndrome]]** | Argentaffinomas (neuroendocrine tumors) hyper-secrete [[serotonin]]. This diverts up to 60% of available tryptophan away from the niacin synthesis pathway toward serotonin production. |
| **[[Isoniazid]] (INH) Therapy** | Used for tuberculosis, this drug competitively inhibits Pyridoxal phosphate (Vitamin B6), a required cofactor for converting tryptophan to niacin. |

> **Mnemonic for Causes of Pellagra: "CHIM"**
> **C**orn/Maize diet
> **H**artnup Disease
> **I**NH (Isoniazid) therapy
> **M**alignant Carcinoid Syndrome

### Therapeutic Uses and Toxicity
#### Pharmacological Uses
*   **Hyperlipidemias:** Nicotinic acid (but not nicotinamide) administered in megadoses (1.5 to 3 grams/day) is an effective lipid-modifying agent. 
*   It significantly lowers Total cholesterol, [[Lipid Metabolism And Transport/Cholesterol\|LDL cholesterol]], and VLDL triglycerides while substantially raising heart-protective [[High Density Lipoprotein|HDL cholesterol]]. 

#### Toxicity (Hypervitaminosis B3)
High doses of Niacin can lead to significant adverse effects:
*   **Cutaneous Flushing:** Prostaglandin-mediated intense vasodilation, flushing, and pruritus. It can be prevented by premedication with **[[Aspirin#Aspirin|Aspirin]]** or concurrent use of **Laropiprant** (a selective Prostaglandin D2 receptor antagonist).
*   **Hepatotoxicity:** The most serious side effect, particularly with sustained-release formulations, which can present as elevated [[Alanine transaminase|transaminases]] or even fulminant hepatitis.
*   **Metabolic Derangements:** Includes glucose intolerance and [[Gout and Hyperuricemia|hyperuricemia]] (which can precipitate gout). 
*   **Gastric Irritation:** Can exacerbate [[peptic ulcer disease]].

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
