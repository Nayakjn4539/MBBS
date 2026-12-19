---
status: pending
tags: []
subject: Biochemistry
topic: Nutrition
up: 667
---

# Vitamin E

### Chemistry and Active Forms
Vitamin E is a fat-soluble vitamin that occurs as a mixture of several closely related organic compounds known as tocopherols and tocotrienols. 
*   **Active Form:** alpha-tocopherol (α-tocopherol) is the most biologically active and potent form.
*   **Structure:** It consists of a chromane ring (tocol ring) attached to an isoprenoid side chain.
*   **Vitamers:** There are eight naturally occurring vitamers (alpha, beta, gamma, delta tocopherols and tocotrienols), differing by methyl substitutions on the ring.

> [!warning] Diagram Alert
> Chemical structure of alpha-tocopherol showing the chromane ring and isoprenoid side chain

### Absorption, Transport, and Storage
*   **Absorption:** Absorbed in the small intestine along with dietary fats. It requires the presence of [[bile salts]] and pancreatic lipase for micelle formation and normal absorption.
*   **Transport:** Incorporated into [[chylomicrons]] in the enterocytes and transported via the lymphatic system to the general circulation. The liver receives it and exports it to target tissues packaged inside very-low-density lipoproteins (VLDL).
*   **Storage:** Unlike other vitamins that are predominantly stored in the liver, the major site of Vitamin E storage is the adipose tissue.

### Metabolic Roles and Functions
Vitamin E is the most powerful naturally occurring lipid-soluble antioxidant in the body. Its functions are largely based on its antioxidant properties:
1.  **Chain-Breaking Antioxidant:** It acts as a free radical scavenger. It protects the structural and functional integrity of cell membranes by preventing the [[lipid peroxidation]] of [[Lipid Chemistry|polyunsaturated fatty acids]] (PUFA).
2.  **Protection of Erythrocytes:** By preventing the oxidation of the red blood cell membrane, it protects [[Red Cells|erythrocytes]] against hemolysis induced by [[reactive oxygen species]] (ROS) and [[Hydrogen Peroxide as Disinfectant\|hydrogen peroxide]].
3.  **Prevention of Atherosclerosis:** It reduces the oxidation of [[low-density lipoproteins]] (LDL). Since oxidized LDL is highly atherogenic, Vitamin E plays a role in reducing the risk of [[Cardiovascular Diseases|cardiovascular disease]].
4.  **Synergy with Vitamin C and Selenium:** 
    *   [[Vitamin C]] (ascorbic acid) regenerates the active, reduced form of Vitamin E from the tocopheroxyl radical (oxidized form).
    *   [[Selenium]] (a component of the enzyme glutathione peroxidase) destroys peroxides, thereby sparing and decreasing the overall requirement for Vitamin E.
5.  **Preservation of Other Vitamins:** Prevents the oxidative destruction of [[vitamin A]] and carotenes in the intestines and tissues.

> [!warning] Diagram Alert
> Flowchart illustrating the antioxidant cascade where Vitamin C regenerates Vitamin E from its oxidized tocopheroxyl radical form

### Dietary Sources and Requirements

| Category | Details |
| :--- | :--- |
| **Rich Dietary Sources** | Vegetable oils (wheat germ oil, sunflower oil, safflower oil, cotton seed oil, corn oil), nuts, eggs, lettuce, and alfalfa. |
| **Poor Sources** | Unlike Vitamin A and D, **fish liver oils are devoid of Vitamin E**. |
| **Daily Requirement (RDA)** | **Adult Males:** ~10 mg/day <br> **Adult Females:** ~8 mg/day <br> **Pregnancy:** 10 mg/day <br> **Lactation:** 12–15 mg/day |
| **Crucial Dietary Link** | The required intake of Vitamin E increases proportionately with a higher dietary intake of polyunsaturated fatty acids (PUFA). |

### Deficiency Manifestations
Dietary deficiency is rare but can occur in individuals with fat malabsorption syndromes (e.g., [[abetalipoproteinemia]], [[cystic fibrosis]], biliary obstruction) or in premature infants with low fat stores.

#### Hematological
*   **[[Auto-immune hemolytic anemia|Hemolytic Anemia]]:** Due to increased fragility of erythrocytes from unopposed lipid peroxidation of the cell membranes.

#### Neurological 
*   **Axonal Degeneration:** Affects large myelinated axons, primarily the posterior columns and [[spinocerebellar tracts]].
*   **Peripheral Neuropathy:** Presents initially as areflexia and progresses to an ataxic gait.
*   **Sensory Loss:** Decreased position sense (proprioception) and vibration sense.
*   **[[Spinocerebellar Ataxia]]:** Cerebellar signs, [[nystagmus]], and ophthalmoplegia.

#### Ocular
*   **Pigmentary Retinopathy:** Degeneration of the macula/retina.
*   **Retrolental Fibroplasia:** A severe complication seen in premature infants exposed to high oxygen therapy, preventable by Vitamin E supplementation.

> **Mnemonic for Vitamin E Deficiency:**
> **"H.A.I.R"**
> **H**emolytic anemia
> **A**taxia (spinocerebellar)
> **I**mpaired reflexes (peripheral neuropathy / areflexia)
> **R**etinopathy (pigmentary) / **R**etrolental fibroplasia

### Hypervitaminosis E (Toxicity)
*   Vitamin E is the *least toxic* of the [[Vitamins (Fat Soluble - A, D, E, K)|fat-soluble vitamins]]. 
*   However, megadoses (e.g., >1000 IU/day) can act as a mild anticoagulant.
*   **Interference:** It competitively interferes with the action of [[Vitamin K]] in the gamma-carboxylation of blood clotting factors, leading to a tendency to hemorrhage and increased [[Abnormalities of Coagulation|prothrombin time]].

### Therapeutic Uses
Pharmacological doses of Vitamin E are utilized clinically in specific scenarios:
1.  Prevention of retrolental fibroplasia, bronchopulmonary dysplasia, and intraventricular hemorrhage in premature infants.
2.  Treatment of intermittent claudication (improves circulation and oxygen utilization in muscle tissues).
3.  Management of fibrocystic breast disease.
4.  As a supplemental antioxidant to delay the aging process and lower cardiovascular disease risks.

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
