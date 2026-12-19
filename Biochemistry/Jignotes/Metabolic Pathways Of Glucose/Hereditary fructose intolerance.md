---
status: pending
tags: []
subject: Biochemistry
topic: Metabolic Pathways Of Glucose
up: 328
---
# Hereditary fructose intolerance

### Hereditary Fructose Intolerance (HFI)

**Hereditary Fructose Intolerance (HFI)** is a severe, potentially fatal [[Inborn errors of metabolism|inborn error of metabolism]] that affects the utilization of [[fructose]] in the body. It presents significantly when an infant is weaned off breast milk and introduced to fruit juices or sweetened formulas.

#### Genetics & Epidemiology
*   **Inheritance Pattern:** [[Autosomal recessive]] trait.
*   **Incidence:** Approximately 1 in 20,000 live births.
*   **Carrier Frequency:** 1 in 70 individuals are carriers of the abnormal gene.
*   **Gene Location:** The gene encoding the defective enzyme is located on chromosome 9q22.3.

#### Biochemical Defect and Pathophysiology
The core metabolic defect in HFI lies in the liver's inability to safely process fructose due to the absence of a crucial enzyme.

*   **Defective Enzyme:** **Aldolase B** (Fructose-1,6-Bisphosphate Aldolase). 
*   **Normal Function:** Aldolase B normally cleaves fructose-1-phosphate into dihydroxyacetone phosphate (DHAP) and glyceraldehyde.
*   **Pathological Mechanism:** 
    1.  Due to the enzyme deficiency, fructose-1-phosphate cannot be metabolized and rapidly accumulates intracellularly in the liver and kidneys.
    2.  This accumulation acts as an intracellular trap for inorganic phosphate ($P_i$), leading to severe depletion of $P_i$ and [[Adenosine Triphosphate|ATP]] within the cells.
    3.  The drop in ATP levels causes a compensatory rise in adenosine monophosphate (AMP), which is subsequently degraded, leading to excess [[Uric Acid Synthesis Inhibitors\|uric acid]] production and **[[Gout and Hyperuricemia|hyperuricemia]]**.
    4.  Accumulated fructose-1-phosphate allosterically inhibits [[glycogen phosphorylase]], which halts **[[glycogenolysis]]**. 
    5.  Decreased ATP severely impairs **[[gluconeogenesis]]**, leading to profound **[[Hypoglycemia in neonate|hypoglycemia]]** with fasting or fructose ingestion.
    6.  Depletion of ATP also diminishes protein synthesis, significantly dropping the levels of essential blood-clotting factors.

> [!warning] Diagram Alert
> Flowchart showing the metabolism of fructose in the liver, highlighting the blockade at Aldolase B, subsequent accumulation of Fructose-1-Phosphate, depletion of ATP and inorganic phosphate, and downstream inhibition of gluconeogenesis and glycogenolysis

#### Clinical Manifestations
Patients with HFI are usually asymptomatic until fructose or [[sucrose]] (table sugar) is ingested.

*   **Acute Symptoms (Post-ingestion):**
    *   Severe symptomatic hypoglycemia.
    *   Vomiting, lethargy, and irritability.
    *   Profuse sweating and convulsions (due to low blood glucose).
    *   Lactic acidemia and hyperuricemia.
*   **Chronic Symptoms/Complications:**
    *   Hepatomegaly (liver enlargement) and [[jaundice]].
    *   Hemorrhage (due to decreased clotting factors).
    *   Renal dysfunction and progressive [[Acute renal failure|kidney failure]].
    *   [[Failure to thrive]] and poor weight gain. 
    *   If untreated, chronic exposure to fructose leads to irreversible liver failure and death.

> **Exam High-Yield Fact:** Individuals with HFI naturally develop a strong aversion to sweets and fruits. Because of this avoidance, they typically exhibit a complete **absence of dental caries**.

#### Laboratory Diagnosis
The diagnosis of HFI relies on identifying reducing sugars in the urine and differentiating them from glucose. 

| Diagnostic Test | Finding in HFI | Biochemical Rationale |
| :--- | :--- | :--- |
| **Benedict's test** | **Positive** | Detects the presence of reducing substances (fructose) in urine. |
| **Seliwanoff's test** | **Positive** | Confirms the presence of a ketose sugar (fructose). |
| **Glucose oxidase test** | **Negative** | Differentiates fructose from glucose; confirms the reducing sugar is *not* glucose. |
| **Enzyme assay** | **Deficient** | Assaying liver cells from a biopsy will confirm absent Aldolase B activity. |
| **DNA-based testing** | **Mutated** | Non-invasive genetic testing for the mutation on chromosome 9q22.3. |

#### Treatment & Management
*   **Dietary Elimination:** Complete and lifelong exclusion of all sources of fructose, sucrose, and sorbitol (which can be converted to fructose) from the diet. 
*   Avoidance of sweetened cereals, fruit juices, honey, and commercial soft drinks sweetened with high-fructose corn syrup.
*   Immediate relief of acute hypoglycemic symptoms is achieved by withdrawing fructose from the diet. 

***

**Mnemonic to remember Hereditary Fructose Intolerance:**
**"FAB-4"**
*   **F** - **Fructose** accumulation
*   **A** - **Aldolase B** deficiency
*   **B** - **B**lood sugar drops (Severe hypoglycemia)
*   **4** - **4** organ issues: Liver damage, Kidney failure, GI (vomiting), and Bleeding (clotting factors down)

***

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
