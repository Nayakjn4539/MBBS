---
status: pending
tags: []
subject: Pharmacology
topic: Hematinics
up: 659
---

# Oral Iron Supplements

**Oral iron supplements** are the primary pharmacological agents used in the management of [[iron deficiency anemia]] and to replenish depleted iron stores in the body.

#### Indications
*   Treatment of **iron deficiency anemia** (microcytic, hypochromic anemia) secondary to blood loss, nutritional deficiency, or poor absorption.
*   **Prophylaxis** in states of increased iron demand, such as pregnancy, lactation, and periods of accelerated growth in infancy.

#### Mechanism of Action and Pharmacokinetics
*   **Supplementation:** Provides exogenous **elemental iron** required for the synthesis of [[hemoglobin]], [[myoglobin]], and essential iron-dependent enzymes (e.g., [[cytochromes]], [[catalase]]).
*   **Absorption Site:** Maximum absorption occurs in the **[[Parts of GI System|duodenum]]** and upper **jejunum**.
*   **Role of Gastric Acid:** Acidic conditions in the stomach are crucial because they maintain iron in the reduced **ferrous form** (Fe2+), which is much more soluble and readily absorbed than the oxidized **ferric form** (Fe3+).
*   **Regulation:** Absorption is inversely proportional to the body's current iron stores. It is tightly regulated by the protein **apoferritin** within the intestinal mucosal cells and the hepatic hormone **hepcidin**.
*   **Excretion:** There is no physiological mechanism for active iron excretion; minor losses occur via exfoliation of intestinal mucosal cells, sweat, urine, and menstrual blood.

> [!warning] Diagram Alert
> Flowchart illustrating the absorption of oral iron in the duodenum, its conversion from the ferric to the ferrous state by gastric acid, binding to apoferritin to form ferritin in mucosal cells, and eventual transport into the blood via transferrin.

#### Common Oral Iron Preparations
Different salts contain varying percentages of **elemental iron**, which is the active component required for dosing calculations.

| Iron Preparation | Percentage of Elemental Iron |
| :--- | :--- |
| **Carbonyl iron** | 100% |
| **Ferrous fumarate** | 33% |
| **Ferrous sulfate** (anhydrous/dried) | 30 - 32% |
| **Ferrous sulfate** (hydrated) | 20% |
| **Ferrous gluconate** | 12% |

#### Dosage and Administration Principles
*   **Traditional Dosing:** 150 to 200 mg/day of **elemental iron** divided into 2 to 3 doses for adults. 
*   **Modern Dosing Strategy:** Recent data suggests that **once-daily dosing** (e.g., ferrous sulfate 325 mg once daily) on an empty stomach maximizes absorption. Dosing more than once a day can paradoxically decrease absorption by elevating hepcidin levels, while simultaneously increasing the risk of adverse GI effects.
*   **Pediatric Dosing:** Children (15-30 kg) typically receive half the adult dose, or 3 to 5 mg/kg/day of elemental iron.
*   **Prophylactic Dosing:** 15 to 30 mg/day of elemental iron is adequate for preventing deficiency in pregnant women.
*   **Administration:** Should ideally be taken on an empty stomach for maximum absorption, though it may be taken after meals if gastric irritation is severe.

#### Therapeutic Response and Monitoring
*   **Symptomatic Relief:** Patients often report a feeling of well-being and reduced fatigue within a few days of initiating therapy.
*   **Hematological Response:** The optimal expected rise in **hemoglobin** concentration is **0.7 to 1.0 g/dL/week**. Reticulocyte count increases significantly in the first 1-2 weeks.
*   **Duration of Therapy:** Treatment must continue until hemoglobin normalizes (usually 4 to 8 weeks), *followed by an additional 3 to 6 months* of continuous therapy to fully replenish tissue **iron stores** (e.g., [[Iron Storage|ferritin]]).

#### Adverse Effects
Oral iron is notorious for dose-dependent gastrointestinal (GI) side effects. 

*Mnemonic for Oral Iron Side Effects:* **IRON**
*   **I**rritation (Gastric irritation, heartburn, and epigastric pain)
*   **R**educed appetite / Nausea and vomiting
*   **O**bstipation ([[constipation]] is very common, though [[Epidemiology & control of acute diarrheal disease|diarrhea]] can also occur)
*   **N**on-hazardous black stools (due to unabsorbed iron sulfide; must reassure patient it is not melena)

#### Drug and Food Interactions
*   **Enhancers of Absorption:**
    *   **Ascorbic acid** (Vitamin C) â‰¥ 200 mg increases iron absorption by keeping it in the ferrous state, but it may exacerbate GI toxicity.
*   **Inhibitors of Absorption:**
    *   **Antacids**, **[[proton pump inhibitors]]** (PPIs), and **[[H2 receptor antagonists]]**: Raise gastric pH, significantly reducing iron solubility and absorption.
    *   **Food/Beverages:** Tannins (in tea and coffee), phytates (in cereals), and [[calcium]] (in milk) complex with iron and prevent its absorption.
    *   **[[Cholestyramine]]**: Binds iron in the gut.
*   **Drugs Inhibited by Iron:**
    *   Iron chelates and reduces the absorption of **[[tetracyclines]]**, **[[Fluroquinolones|fluoroquinolones]]**, and **levothyroxine**. Doses should be separated by at least 2 hours.

#### Acute Iron Toxicity (Overdose)
Primarily seen in accidental ingestion by infants and young children.
*   **Clinical Presentation:** Severe necrotizing gastroenteritis, [[hematemesis]], bloody diarrhea, abdominal pain, lethargy, [[Cyanosis in newborn|cyanosis]], followed by severe [[metabolic acidosis]] and cardiovascular collapse.
*   **Management:**
    *   Do NOT use activated charcoal (it does not bind iron effectively).
    *   Gastric lavage may be utilized to remove unabsorbed pills.
    *   Supportive care (fluids, correction of metabolic acidosis).
    *   **Specific Antidote:** **Deferoxamine** (Desferrioxamine) via intramuscular or intravenous routes. It acts as a specific chelating agent that binds free iron to form a water-soluble complex (ferrioxamine) excreted by the kidneys.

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
