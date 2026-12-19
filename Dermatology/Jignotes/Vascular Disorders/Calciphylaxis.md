---
status: pending
tags: []
subject: Dermatology
topic: Vascular Disorders
up: 164
---


# Calciphylaxis (Calcific Uremic Arteriolopathy)

## Overview and Pathogenesis
Calciphylaxis is a severe, life-threatening vascular disorder characterized by profound vascular calcification and [[tissue necrosis]]. 
*   It is most commonly associated with [[secondary hyperparathyroidism]] and [[Acute renal failure\|renal failure]] (specifically [[chronic renal failure]] or end-stage renal disease).
*   Occasionally, the condition arises in patients with [[Hyperparathyroidism#Primary Hyperparathyroidism|primary hyperparathyroidism]].
*   Rarely, it presents as non-uremic calciphylaxis in individuals with normal renal and parathyroid function.

## Clinical Features
The clinical presentation is dramatic and progresses rapidly if left unrecognized:
1.  **Early Lesions:** The condition typically begins with erythema or early [[Hemorrhagic Disorders|purpura]].
2.  **Progression:** These early areas rapidly evolve into severely painful, necrotic skin lesions.
3.  **Ulceration:** The necrotic areas frequently break down into deep ulcerative lesions that are highly resistant to healing.
4.  **Distribution:** Disease can present with a proximal distribution, a distal distribution, or a combination of both. 

## Prognosis and Complications
The morbidity and mortality associated with calciphylaxis are exceptionally high:
*   **Most Common Cause of Death:** Infection of open wounds leading to systemic [[Sepsis|septicemia]].
*   **Mortality Rates:** Approximately 50% at 1 year and 80% at 2 years.
*   **High-Risk Subgroups:** Mortality doubles in patients who develop ulcerative lesions. Furthermore, patients presenting with both proximal and distal disease face a staggering 1-year mortality rate of 90%.

## Exacerbating and Triggering Factors
Several medications and supplements can precipitate or worsen calciphylaxis. These must be discontinued immediately upon diagnosis.

**Mnemonic to remember common triggers:** **VIC-W** 
*   **V** - [[Vitamin D]]
*   **I** - [[Iron]]
*   **C** - [[Calcium]] supplements
*   **W** - Warfarin (can cause warfarin-induced calciphylaxis)

## Diagnosis
Accurate diagnosis relies on a combination of clinical suspicion, imaging, and meticulous histological examination.

> [!warning] Diagram Alert
> Flowchart illustrating the diagnostic workup for a patient presenting with painful necrotic skin lesions and chronic renal failure, branching into plain radiography and incisional biopsy

### 1. Imaging
*   Plain x-ray films of the affected areas may reveal a highly characteristic net-like pattern of vascular calcification.

### 2. Biopsy Guidelines
*   **Technique:** An incisional biopsy is preferred over a simple punch biopsy because the sample must be deep and large enough to identify the necessary diagnostic features in the deep vasculature.
*   **Site Selection:** The biopsy should be taken from an area adjacent to the necrosis, specifically targeting zones of erythema or early purpura.

### 3. Histopathology
*   Routine vascular calcification is found in almost all patients with chronic renal failure; therefore, its presence alone *cannot* confirm the diagnosis of calciphylaxis.
*   **Definitive Histological Triad:** Diagnosis requires the concurrent demonstration of tissue damage (necrosis), extravascular calcification, and [[thrombosis]] located within the arterioles of the dermis and subcutaneous tissue.

## Management and Treatment
Because of the aggressive nature of the disease and its high mortality, patients are frequently treated with a multi-modality approach simultaneously.

| Treatment Category | Specific Interventions and Agents |
| :--- | :--- |
| **Metabolic Control** | Directed at correcting abnormal calcium metabolism.<br>• Use of low-calcium dialysate.<br>• Administration of non-calcium carbonate phosphate binders.<br>• Utilization of [[cinacalcet]] and [[bisphosphonates]]. |
| **Targeted Pharmacotherapy** | • Intravenous sodium thiosulfate is a primary intervention.<br>• Intralesional sodium thiosulfate may play a role in managing localized disease.<br>• Specifically shown to successfully treat warfarin-induced calciphylaxis. |
| **Wound and Pain Management** | • Aggressive pain control is strictly essential.<br>• Gentle debridement of ulcerations is associated with both improved healing and increased overall survival.<br>• Hyperbaric oxygen therapy can be utilized as a beneficial adjunctive therapy to promote ulcer healing. |
| **Surgical Intervention** | • Parathyroidectomy should be reserved for refractory cases demonstrating continued, marked elevation of [[parathyroid hormone]] (PTH) despite aggressive medical therapy. |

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
