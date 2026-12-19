---
status: pending
tags: []
subject: Biochemistry
topic: Aromatic And Heterocyclic Amino Acid Metabolism
up: 523
---

# Carcinoid Tumours

### Carcinoid Tumours (Argentaffinomas)

Carcinoid tumours are slowly growing, locally malignant neuroendocrine tumours that predominantly arise from the argentaffin cells of the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]] (mostly in the small intestine and appendix) or the bronchus. They are notable in biochemistry due to their profound impact on tryptophan metabolism.

> [!warning] Diagram Alert
> flowchart showing the normal versus abnormal metabolic diversion of tryptophan into the serotonin pathway leading to pellagra and elevated 5-HIAA

#### Biochemical Pathogenesis

Normally, the body utilizes [[tryptophan]] for two major pathways: protein synthesis and [[Vitamin B3|niacin]] (Vitamin B3) production, with only about 1% of dietary tryptophan being channelled into the synthesis of [[serotonin]] (5-hydroxytryptamine). 

In the presence of a functioning carcinoid tumour, this metabolic balance is drastically disrupted:
* **Serotonin Overproduction:** Up to 60% of the body's tryptophan pool is diverted toward the synthesis of serotonin by the neoplastic argentaffin cells.
* **Secondary Niacin Deficiency:** Because the vast majority of tryptophan is "stolen" for serotonin synthesis, the NAD+ pathway is starved of its precursor. This leads to a secondary deficiency of niacin, presenting clinically as pellagra.

#### Clinical Features: Carcinoid Syndrome

When carcinoid tumours release large amounts of vasoactive substances (primarily serotonin) into the systemic circulation, it produces a constellation of symptoms known as [[Neuroendocrine Neoplasms#Carcinoid Syndrome|carcinoid syndrome]]. 

> **Mnemonic for Carcinoid Syndrome Features:** **"F-D-R's BP"**
> * **F**lushing (cutaneous) and **F**luctuating Hypertension
> * **D**iarrhea (intermittent and secretory)
> * **R**espiratory wheeze (bronchoconstriction)
> * **B**ad skin/brain/bowels (Pellagra-like symptoms)
> * **P**ersistent sweating

* **Gastrointestinal:** Intermittent [[Epidemiology & control of acute diarrheal disease|diarrhea]] (seen in 32-84% of cases).
* **Vasomotor:** Severe cutaneous flushing (63-75% of cases), profound [[Sweating Mechanism\|sweating]], and either fluctuating hypertension or [[Postural Hypotension|hypotension]].
* **Pulmonary:** Bronchoconstriction resembling asthma.
* **Nutritional:** Pellagra (characterized by the classic "3 Ds": [[Atopic Dermatitis|dermatitis]], diarrhea, and [[Vascular Dementia|dementia]]) due to the depletion of tryptophan and niacin.

#### Diagnostic Biochemical Markers

The diagnosis of carcinoid syndrome heavily relies on identifying the overproduction of serotonin and its terminal catabolite.

* **Urinary 5-HIAA (5-Hydroxyindoleacetic acid):** 
  * Serotonin is degraded by [[Monoamine Oxidase Inhibitors|monoamine oxidase]] (MAO) into [[5-Hydroxyindoleacetic Acid|5-HIAA]], which is excreted in the urine.
  * *Normal values:* 2-7 mg/day.
  * *Diagnostic values:* A 24-hour urinary 5-HIAA level exceeding 25 mg/day is strongly suggestive. In functioning metastatic carcinoid tumours, it frequently exceeds 350 mg/day. 
  * *Clinical Pearl:* Patients must avoid dietary sources of serotonin (like bananas, tomatoes, pineapples, red plums, and avocados) and certain medications (like cough syrups containing glycerol guaiacolate) for 72 hours prior to collection to prevent false positives.
* **Serum Serotonin:** Levels are markedly elevated (>40 mg/dL) in carcinoid tumours.
* **Neuroendocrine Markers:** The tumour cells can also be identified by measuring blood levels of specific proteins such as Chromogranin A, Neuron specific enolase (NSE), and Synaptophysin.

#### Typical vs. Atypical Carcinoid Tumours

Carcinoid tumours are classified into typical and atypical variants based on their anatomical origin and specific biochemical defects.

| Feature | Typical Carcinoid | Atypical Carcinoid |
| :--- | :--- | :--- |
| **Origin Site** | Midgut carcinoid | Foregut carcinoid |
| **Enzyme Defect** | No enzyme defect | Deficiency of aromatic amino acid decarboxylase |
| **Pathophysiology** | Excess serotonin is fully synthesized and released by the tumour into the blood. | Tumour cannot convert 5-hydroxytryptophan (5-HTP) to serotonin. Instead, 5-HTP builds up and is converted to serotonin later within the kidneys. |
| **Blood Serotonin** | Increased (both free and platelet-bound) | Normal |
| **Urinary 5-HIAA** | Markedly Increased | Only slightly elevated |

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
