---
status: pending
tags: []
subject: Pediatrics
topic: Micronutrients In Health And Disease
up: 96
---

# Vitamin B6

### Vitamin B6 ([[Vitamin B6|Pyridoxine]])

#### Overview and Biochemistry
Vitamin B6 is an essential water-soluble vitamin that occurs in nature in three interconvertible forms: 
*   **Pyridoxine**
*   **Pyridoxal** (the principal form found in the body and in food)
*   **Pyridoxamine**

Within the body, it is converted to its active coenzyme form, **pyridoxal phosphate**.

#### Physiological Functions
Pyridoxal phosphate acts as a vital coenzyme in various metabolic pathways, primarily involving amino acid metabolism. Its key functions include:
*   **Neurotransmitter Synthesis**: Essential for the synthesis of **[[gamma-aminobutyric acid]]** (GABA, an inhibitory neurotransmitter) and **[[serotonin]]**. 
*   **Hematopoiesis**: Required for the synthesis of **[[hemoglobin]]**.
*   **Nervous System Integrity**: Plays a major role in the synthesis of **[[Signal Transmission in Myelinated Fibers|myelin]]** (sphingolipids).
*   **Metabolic Pathways**: Involved in the regeneration of **[[Folate|folate]]** and metabolism of amino acids.

> [!warning] Diagram Alert
> Flowchart illustrating the conversion of dietary Vitamin B6 to Pyridoxal Phosphate and its subsequent role in synthesizing GABA, Serotonin, Myelin, and Hemoglobin

#### Dietary Sources and Recommended Daily Allowance (RDA)
Vitamin B6 is widely distributed in food. Primary dietary sources include:
*   **Animal sources**: Meat, liver, egg yolk
*   **Plant sources**: Whole-grain cereals, vegetables, soya beans, walnuts

| Age Group | Recommended Daily Allowance (RDA) |
| :--- | :--- |
| **< 6 months** | 0.1 mg |
| **6-12 months** | 0.3 mg |
| **1-3 years** | 0.5 mg |
| **4-8 years** | 0.6 mg |
| **9-13 years** | 1.0 mg |
| **> 13 years** | 1.3 mg |

*Note: General requirements for non-pyridoxine-dependent individuals are approximately 0.5 mg/day in infancy and 1.0 mg/day in older children.*

#### Causes of [[Vitamins (Water Soluble - B Complex, C)|Vitamin B6 Deficiency]]
Primary dietary deficiency is rare but can occur due to:
*   **Drug Interactions**: Use of the antitubercular drug **[[Isoniazid]]** (INH) directly inhibits the activation of pyridoxine. **Penicillamine** can also cause deficiency.
*   **Dietary Processing**: Prolonged heat processing of milk and cereals.
*   **Unsupplemented Diets**: Use of unsupplemented milk formulae or elemental diets.
*   **Malabsorption States**: Conditions like **[[celiac disease]]**.
*   **Associated Deficiencies**: Often seen concurrently with deficiencies of other B-vitamins or with severe protein deficiency.

#### Clinical Features of Deficiency
The clinical presentation of Vitamin B6 deficiency affects multiple organ systems:
*   **Neurological**: 
    *   **Peripheral neuropathy** (neuritis)
    *   **Refractory seizures** (especially notable in newborns and infants)
*   **Hematological**: 
    *   **Microcytic anemia** (specifically **sideroblastic anemia**), which is often aggravated by intercurrent infections.
*   **Dermatological & Mucosal**: 
    *   **Cheilosis** and **angular stomatitis**
    *   **Glossitis**
    *   **Seborrhea** (seborrheic dermatitis)
*   **Immunological & Systemic**:
    *   Impaired immunity and **[[lymphopenia]]**
    *   **Hyperglycinemia**
    *   **Oxaluria** with the potential development of **bladder stones**

> **Mnemonic for Vitamin B6 Deficiency Signs:**
> **The 4 S's of B6:**
> *   **S**eizures (refractory in newborns)
> *   **S**ideroblastic anemia (microcytic)
> *   **S**kin issues (seborrhea, stomatitis)
> *   **S**ensory neuropathy (peripheral neuritis)

#### Diagnostic Evaluation
Specific biochemical tests can confirm suspected Vitamin B6 deficiency:
*   **Tryptophan load test**: Increased excretion of **xanthurenic acid** in the urine after an oral dose of the amino acid [[tryptophan]].
*   **Enzyme Assays**: Decreased activity of **glutamine-oxaloacetic acid transaminase** (AST) in red blood cells.

#### Management and Treatment
Treatment is tailored to the underlying cause and the severity of the clinical presentation:
*   **Prophylaxis with INH Therapy**: Patients receiving **Isoniazid** should be given **10-50 mg/day** of oral pyridoxine to prevent peripheral neuropathy.
*   **Refractory Seizures**: In cases of neonatal or refractory seizures, **100 mg** of pyridoxine is injected intramuscularly (IM) or intravenously (IV).
*   **Pyridoxine Dependency**: This is a specific genetic disorder of the apoenzyme rather than a simple deficiency. It presents with pyridoxine-dependent convulsions and anemia. Treatment requires lifelong high-dose supplementation (e.g., **50-100 mg/day**).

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
