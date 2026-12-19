---
status: pending
tags: []
subject: Pediatrics
topic: Micronutrients In Health And Disease
up: 92
---

# Vitamin B1

### Biochemistry and Physiology of Vitamin B1
**Vitamin B1**, commonly known as **[[Vitamin B1|thiamine]]**, is an essential water-soluble vitamin. It is not synthesized in the human body and must be obtained through the diet. 

*   **Active Form:** The biologically active form is **thiamine pyrophosphate**.
*   **Key Functions:**
    *   Acts as a crucial coenzyme for enzymes such as **transketolase** and **pyruvate dehydrogenase** involved in [[glycolysis]]. 
    *   Essential for energy generation in the **[[citric acid cycle]]**, which is highly active in the [[heart]] and brain.
    *   Required for normal **[[mitochondrial function]]**.
    *   Plays a role in the synthesis of the neurotransmitter **[[acetylcholine]]**.

> [!warning] Diagram Alert
> Metabolic pathways involving Thiamine Pyrophosphate as a co-enzyme including glycolysis and citric acid cycle

### Dietary Sources and Properties
*   **Rich Sources:** Human milk, cow milk, unpolished grains (cereals), pulses, [[yeast]], eggs, organ meats (such as liver and [[kidney]]), legumes, and nuts. 
*   **Chemical Stability:** Thiamine is highly sensitive and is readily destroyed by heat, alkali, sulfites, pasteurization, and sterilization. Milling and refining processes (e.g., polishing rice) remove the vitamin B-containing husks, drastically reducing its content.

### Recommended Daily Allowance (RDA)
The general requirement for thiamine is closely tied to carbohydrate intake and is estimated at **0.4 mg per 1000 calories** of carbohydrate intake.

| Age Group | Daily Requirement (mg) |
| :--- | :--- |
| **< 6 months** | 0.2 |
| **6-12 months** | 0.3 |
| **1-3 years** | 0.5 |
| **4-8 years** | 0.6 |
| **9-13 years** | 0.9 |
| **> 14 years** | 1.2 |
| **Pregnancy/Lactation** | Minimum of 1.0 |

### Etiology of Deficiency
Primary deficiency occurs rapidly since water-soluble vitamins are not stored in the body in large amounts.
*   **Dietary Lack:** Communities consuming diets predominantly based on **polished rice** or refined flour. 
*   **Maternal Malnutrition:** Exclusively breastfed infants born to **thiamine-deficient mothers** (the mother may remain asymptomatic).
*   **Chronic Alcoholism:** Common in adults due to poor diet and altered metabolism.
*   **Increased Demand / Loss:** Hypermetabolic states or excessive vomiting.

### Clinical Manifestations
Deficiency of thiamine results in a clinical syndrome known as **Beriberi**, which predominantly affects the nervous and cardiovascular systems. It presents in distinct clinical forms:

#### 1. Infantile Beriberi
Typically develops at 2 to 3 months of age in infants fed by thiamine-deficient mothers.
*   **Early signs:** Restlessness, anorexia, vomiting, constipation, and pale waxy skin.
*   **Late/Severe signs:** **Cardiomegaly**, high-output cardiac failure, [[Cyanosis in newborn|cyanosis]], [[Common Respiratory symptoms#Dyspnea|dyspnea]], and **aphonia** (loss of voice). 

#### 2. Dry Beriberi
Characterized by neurological involvement. 
*   **Peripheral neuritis** with burning sensations and paresthesia (predominantly in the feet).
*   Generalized **muscle weakness** and wasting.
*   Tender calf muscles.
*   Loss of position sense and absent tendon reflexes (knee and ankle).
*   *Stocking and glove* sensory loss.

#### 3. Wet Beriberi
Characterized by cardiovascular involvement.
*   High-output **cardiac failure**.
*   **Peripheral edema**.
*   Bounding pulses and prominent peripheral vasodilatation.
*   **Hepatomegaly** (due to a combination of vasodilatation and decreased renal flow).

#### 4. Wernicke-Korsakoff Syndrome
Often seen in adults with chronic alcoholism who fast or vomit, but can occasionally manifest in severe childhood deficiency. It is characterized by a classic triad:
*   **Mental confusion** (apathy, psychosis, dementia).
*   **Ataxia**.
*   **Ocular abnormalities** (including ophthalmoplegia and [[nystagmus]]).

### Diagnosis
The diagnosis is primarily clinical, supported by dietary history and specific biochemical assays.
*   **Red blood cell transketolase activity**: This is the most reliable biochemical indicator and is markedly reduced in deficiency states. 
*   **Urinary thiamine excretion**: Decreased over a 24-hour period.
*   **Metabolite accumulation**: Increased blood **lactate** and **[[pyruvate]]** levels, particularly following exercise.

### Treatment and Management
Thiamine supplementation yields a rapid and dramatic clinical response, with resolution of cardiac and neurological symptoms often occurring within 24 to 48 hours.

*   **Mild Deficiency:** 
    *   Infants and young children: **5-10 mg/day** orally.
    *   Adults: Up to **50 mg/day** orally.
*   **Severe Deficiency (e.g., Cardiac Failure or Encephalopathy):**
    *   **10 mg IV twice daily** for severely ill children.
    *   In extreme cases (like severe infantile cardiac failure), **100 mg daily** via intravenous (IV) or intramuscular (IM) injection. 
*   *Note on Toxicity:* High intakes are generally safe, though massive parenteral doses have been rarely associated with anaphylactic shock.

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
