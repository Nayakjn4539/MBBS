---
status: pending
tags: []
subject: Biochemistry
topic: Hyperlipidemia
up: 430
---

# Xanthomas

### Overview of Xanthomas in Hyperlipidemia

Xanthomas are localized, abnormal accumulations of lipid deposits within the skin, subcutaneous tissues, and tendons. They are prominent clinical markers of underlying hyperlipidemia and dyslipoproteinemia (disorders of lipoprotein metabolism), and their morphological appearance highly correlates with the specific type of [[Lipids|lipid]] (either [[cholesterol]] or [[triacylglycerols]]) that is elevated in the bloodstream.

> [!warning] Diagram Alert
> visual representation of different types of xanthomas including eruptive, tuberous, tendinous, palmar, and xanthelasma on human body parts

### Pathogenesis
The formation of xanthomas occurs when plasma [[lipoproteins]]â€”such as [[Chylomicrons]], Very Low-Density Lipoprotein (VLDL), and [[Low Density Lipoprotein|Low-Density Lipoprotein]] (LDL)â€”leak into the subendothelial space and connective tissues. Once there, these lipids are engulfed by tissue [[macrophages]], converting them into lipid-laden foam cells, which structurally form the xanthomatous lesions.

### Types of Xanthomas

#### 1. Eruptive Xanthomata
*   **Morphology:** Small, yellowish-white papules or nodules that appear in crops or clusters. They can be painless or may become pruritic (itchy).
*   **Location:** Commonly found on the buttocks, backs, and extensor surfaces of the arms and legs.
*   **Lipid Association:** Highly associated with massive deposition of triacylglycerols. These lesions typically disappear when the plasma lipid level falls.
*   **Clinical Correlates:** Seen in Familial chylomicronemia syndrome (Type I hyperlipoproteinemia) and Type V hyperlipoproteinemia where Chylomicrons and [[Very low density Lipoprotein|VLDL]] are grossly elevated.

#### 2. Tuberous Xanthomata
*   **Morphology:** Large, firm, painless, yellow plaques or nodules. 
*   **Location:** Found predominantly over extensor surfaces, particularly the elbows and knees.
*   **Lipid Association:** Contain a mixture of triacylglycerols and cholesterol.
*   **Clinical Correlates:** Frequently seen in Familial dysbetalipoproteinemia (Type III pattern) and occasionally in [[Familial hypercholesterolemia]] (Type IIa).

#### 3. Tendinous Xanthomata
*   **Morphology:** Subcutaneous, firm, nodular masses firmly attached to tendons.
*   **Location:** Primarily over the Achilles tendon and the extensor tendons of the dorsum of the hands.
*   **Lipid Association:** Highly rich in cholesterol. 
*   **Clinical Correlates:** Hallmarks of heterozygous and homozygous Familial hypercholesterolemia (Type IIa pattern due to LDL receptor defect) and Sitosterolemia.

#### 4. Tuberoeruptive Xanthomata
*   **Morphology:** Begin as clusters of small papules that can merge and grow to the size of small grapes.
*   **Location:** Frequently on elbows, knees, or buttocks.
*   **Clinical Correlates:** Almost pathognomonic for Familial dysbetalipoproteinemia (Type III hyperlipoproteinemia) along with palmar xanthomas.

#### 5. Palmar Xanthomas (Xanthomata striata palmaris)
*   **Morphology:** Orange-yellow discolorations and deposits directly within the skin creases.
*   **Location:** Creases of the palms and wrists.
*   **Clinical Correlates:** Pathognomonic for Familial dysbetalipoproteinemia (Type III hyperlipoproteinemia) and can also be seen in severe cholestasis. 

#### 6. Xanthelasma
*   **Morphology:** Soft, yellowish, macular lipid deposits.
*   **Location:** Located under the periorbital skin, most commonly on the medial eyelids.
*   **Lipid Association:** Composed mainly of cholesterol.
*   **Clinical Correlates:** Associated with elevated [[Lipid Metabolism And Transport/Cholesterol\|LDL cholesterol]] and Familial hypercholesterolemia (Type IIa), but can also occur in individuals with normal [[plasma lipids]].

### Clinical Significance and Correlation Table

| Fredrickson Phenotype | Elevated Plasma Lipoproteins | Primary Elevated Lipid | Typical Xanthomas Observed |
| :--- | :--- | :--- | :--- |
| **Type I** | Chylomicrons | Triacylglycerols | Eruptive |
| **Type IIa** | Low-Density Lipoprotein | Cholesterol | Tendon, Tuberous, [[High Density Lipoprotein\|Xanthelasma]] |
| **Type IIb** | [[Low Density Lipoprotein\|LDL]] and VLDL | Cholesterol, Triacylglycerols | None (or extremely rare) |
| **Type III** | IDL (Remnants) | Cholesterol, Triacylglycerols | Palmar, Tuberoeruptive |
| **Type IV** | VLDL | Triacylglycerols | None (usually) |
| **Type V** | Chylomicrons and VLDL | Triacylglycerols | Eruptive |

**Important Note:** Early identification of these lesions is critical. Eruptive xanthomas warn of dangerously high triacylglycerol levels with a high risk of acute [[Acute Pancreatitis|pancreatitis]]. Tendinous and tuberoeruptive/palmar xanthomas signal a very high risk of premature coronary artery disease and [[atherosclerosis]].

### Mnemonic for Quick Recall
To remember the most specific associations between Hyperlipidemia Type and Xanthoma:
**"PET Xanthomas"**
*   **P**almar = Type **III** *(Think: your Palm has 3 main creases).*
*   **E**ruptive = Type **I & V** *(Think: Extreme Triglycerides Erupt out of the skin).*
*   **T**endon = Type **IIa** *(Think: Two main tendons affected - Achilles & hands).*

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
