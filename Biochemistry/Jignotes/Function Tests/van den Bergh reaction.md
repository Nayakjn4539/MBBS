---
status: pending
tags: []
subject: Biochemistry
topic: Function Tests
up: 597.1
Date: 2026-06-30
Time: 08:25
video link:
---
# Van Den Bergh Reaction

The **Van Den Bergh reaction** is a specific, widely used chemical and photometric assay employed in clinical laboratories to estimate and differentiate the types of bilirubin present in blood serum. By fractionating total serum bilirubin into its conjugated and unconjugated components, this test plays a pivotal role in the differential diagnosis of various forms of jaundice.

### Reagents and Chemistry
*   **Van Den Bergh's Diazo Reagent:** The core reagent is a mixture of equal volumes of **sulfanilic acid** (dissolved in dilute hydrochloric acid) and **sodium nitrite**. 
*   **Active Compound:** Mixing these chemicals generates **diazotized sulfanilic acid**.

### Principle of the Reaction
When serum bilirubin is exposed to the diazotized sulfanilic acid, the bilirubin molecule is oxidatively cleaved. It splits into two relatively stable dipyrrylmethene azopigments. 
*   This reaction produces a characteristic **purple or reddish-purple** colored compound known as **azobilirubin**. 
*   The concentration of the generated azopigment is directly proportional to the bilirubin concentration and is quantified by measuring its light absorbance photometrically at an optimal wavelength of **540 nm**.

---

# Types of Reactions and Interpretation

Bilirubin exists in the serum in two major forms: conjugated (water-soluble) and unconjugated (lipid-soluble, bound to albumin). The Van Den Bergh test utilizes their different solubility properties to distinguish between them.

### 1. Direct Positive Reaction
*   **Target:** Measures **Conjugated Bilirubin** (Direct Bilirubin).
*   **Mechanism:** Conjugated bilirubin has highly polar glucuronic acid groups, rendering it highly soluble in water. When the aqueous diazo reagent is added to the serum, it reacts with the water-soluble conjugated bilirubin to produce a purple color *immediately* (usually within 30 seconds to 1 minute). 
*   **Significance:** A direct positive test signifies an elevation in conjugated bilirubin, indicating significant hepatobiliary pathology.

### 2. Indirect Positive Reaction
*   **Target:** Measures **Unconjugated Bilirubin** (Indirect Bilirubin).
*   **Mechanism:** Unconjugated bilirubin is hydrophobic and tightly bound to plasma albumin, making it insoluble in an aqueous solution. Therefore, it does not react directly with the diazo reagent. An organic solvent, typically **methanol or alcohol**, must be added to free the bilirubin from albumin and dissolve it. Only after the addition of the alcohol does the purple color slowly develop (typically within 30 minutes).
*   **Calculation:** The assay done in the presence of alcohol measures the **Total Bilirubin** (both conjugated and unconjugated). The unconjugated fraction is then calculated mathematically rather than measured directly:
    **Indirect Bilirubin = Total Bilirubin - Direct Bilirubin**.

### 3. Biphasic Reaction
*   **Target:** Indicates concurrent elevation of *both* conjugated and unconjugated bilirubin.
*   **Mechanism:** When both fractions are present in increased amounts, a purple color appears immediately upon adding the diazo reagent (due to the conjugated fraction) and the color subsequently *intensifies* after the addition of alcohol (due to the unconjugated fraction reacting).

---

# Clinical Significance: Differential Diagnosis of Jaundice

The specific response of the Van Den Bergh reaction directly aids in determining the underlying etiology of jaundice by identifying which bilirubin fraction is predominantly elevated.

| Type of Jaundice | Underlying Defect | Elevated Bilirubin Fraction | Van Den Bergh Reaction Result |
| -- | -- | -- | -|
| **Hemolytic (Pre-hepatic) Jaundice** | Excessive breakdown of RBCs (hemolysis) overwhelming the liver's conjugation capacity. | Unconjugated Bilirubin | **Indirect Positive** |
| **Obstructive (Post-hepatic) Jaundice** | Mechanical obstruction (e.g., gallstones, tumors) preventing biliary excretion into the gut, causing regurgitation into blood. | Conjugated Bilirubin | **Direct Positive** |
| **Hepatocellular (Hepatic) Jaundice** | Liver cell damage (e.g., viral hepatitis, cirrhosis) impairing both conjugation and biliary excretion. | Conjugated & Unconjugated Bilirubin | **Biphasic** |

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
