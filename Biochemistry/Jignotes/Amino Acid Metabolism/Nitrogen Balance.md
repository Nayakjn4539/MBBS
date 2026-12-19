---
status: pending
tags: []
subject: Biochemistry
topic: Amino Acid Metabolism
up: 479
---
# Nitrogen Balance

### Definition and Concept
Nitrogen Balance evaluates the relationship between the amount of nitrogen intake (primarily in the form of dietary proteins) and the amount of nitrogen excretion (via urine, feces, sweat, and skin). Since there is no true storage form for [[Protein|proteins]] in the body (unlike glycogen for carbohydrates or triacylglycerols for lipids), evaluating nitrogen balance provides direct insight into the state of [[protein turnover]] and overall nutritional status. 

> [!warning] Diagram Alert
> Flowchart demonstrating the amino acid pool dynamics, showing dietary protein input, body protein synthesis and degradation, and nitrogen output via urea, ammonia, and feces.

### Measurement and Calculation
In clinical settings, Nitrogen Balance can be calculated using the following formula:

**Nitrogen Balance = (Protein intake (g) × 0.16) - [Total urinary nitrogen (g) + 3 g]**

*   **Protein to Nitrogen Conversion:** Because dietary proteins contain approximately 16% nitrogen by weight, multiplying the protein intake by 0.16 estimates the nitrogen intake.
*   **The "Fudge Factor" (3 g):** This accounts for the unmeasured, obligatory nitrogen loss through non-urinary routes such as feces, sloughed skin cells, and [[Nail#Nails|nails]].
*   **Urinary Nitrogen:** The majority of excreted nitrogen is found in the urine, primarily as urea, with minor contributions from [[Uric Acid Synthesis Inhibitors\|uric acid]], [[Routine urine analysis|creatinine]], and ammonium ions.

### States of Nitrogen Balance

#### 1. Nitrogen Equilibrium (Zero Nitrogen Balance)
*   **Condition:** Nitrogen intake = Nitrogen excretion.
*   **Physiological State:** The rate of body protein synthesis exactly matches the rate of protein degradation.
*   **Seen In:** Normal, healthy adults maintaining a constant [[Obesity|body weight]] on an adequate diet.

#### 2. Positive Nitrogen Balance
*   **Condition:** Nitrogen intake > Nitrogen excretion.
*   **Physiological State:** Nitrogen is actively being retained in the body, indicating that new tissue proteins are being synthesized and laid down faster than they are broken down.
*   **Seen In:**
    *   Growing infants and children.
    *   Pregnancy (due to fetal growth).
    *   Lactation.
    *   Convalescence (active regeneration of tissues and recovery from major illness or surgery).
*   **Hormonal Control:** Promoted by anabolic hormones such as [[Growth hormone]], [[Insulin]], and [[Androgens]].

#### 3. Negative Nitrogen Balance
*   **Condition:** Nitrogen intake < Nitrogen excretion.
*   **Physiological State:** Nitrogen output exceeds input, meaning that endogenous body proteins (especially muscle proteins and liver proteins) are being broken down and used for energy or [[gluconeogenesis]]. 
*   **Seen In:**
    *   Prolonged [[starvation]] and inadequate caloric intake.
    *   Severe metabolic stress, such as major trauma, surgery, or extensive [[burns]].
    *   Advanced [[Molecualr Basis of Cancer|cancer]] (causing cachexia) or chronic debilitating diseases.
    *   Protein-energy malnutrition syndromes like [[Kwashiorkor]] and [[Marasmus]].
    *   Deficiency of even a single [[Amino Acid|essential amino acid]] (impairs total protein synthesis).
    *   [[Geriatric Health Problems|Senescence]] (old age).
*   **Hormonal Control:** Promoted by catabolic hormones such as Corticosteroids.
*   **Consequence:** If negative nitrogen balance is prolonged, it results in severe muscle wasting, loss of vital organ function, and ultimately death.

### Summary Table: Factors Influencing Nitrogen Balance

| State | Intake vs. Excretion | Clinical/Physiological Examples | Primary Hormonal Drivers |
| :--- | :--- | :--- | :--- |
| **Nitrogen Equilibrium** | Intake = Excretion | Healthy adults | Balanced anabolic & catabolic hormones |
| **Positive Nitrogen Balance** | Intake > Excretion | Pregnancy, Childhood growth, Convalescence | Growth hormone, Insulin, Androgens |
| **Negative Nitrogen Balance** | Intake < Excretion | Starvation, Burns, Kwashiorkor, Trauma | Corticosteroids |

### Easy to Remember Mnemonics

**For Positive Nitrogen Balance**: Think of the **4 P's** of Building Up!
*   **P**regnancy
*   **P**ediatrics (Growth in infants/children)
*   **P**ost-illness recovery (Convalescence)
*   **P**umping iron (Anabolic hormones like androgens/muscle building)

**For Negative Nitrogen Balance**: Think of the **4 S's** of Breaking Down!
*   **S**tarvation (or missing an essential amino acid)
*   **S**tress (Trauma, surgery, burns)
*   **S**ickness (Cancer cachexia, prolonged fever)
*   **S**enescence (Old age)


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
