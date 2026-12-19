---
status: pending
tags: []
subject: Dermatology
topic: Deposition Disorders
up: 232
---

# Calcinosis Cutis

Calcinosis cutis is a deposition disorder characterized by the abnormal accumulation of insoluble calcium salts within the skin and subcutaneous tissue. It presents across a wide spectrum of systemic and localized diseases, dictating a multifaceted approach to diagnosis and treatment.

## Classification and Etiology

Calcinosis cutis is classically divided into four distinct pathophysiological subtypes based on the integrity of the local tissue and the patient's underlying calcium and phosphorus metabolism.

> [!warning] Diagram Alert
> Algorithmic flowchart differentiating the four major subtypes of Calcinosis Cutis based on serum calcium/phosphorus levels and the presence of underlying tissue damage

### 1. Dystrophic Calcification
This is the most common subtype and occurs in damaged, inflamed, or neoplastic tissue despite normal serum calcium and phosphorus levels.
*   **Autoimmune Connective Tissue Diseases:** Frequently seen in [[systemic sclerosis]], CREST syndrome, and [[dermatomyositis]] (including [[juvenile dermatomyositis]]).
*   **Genetic and Fibrosing Disorders:** Complicates conditions such as [[nephrogenic systemic fibrosis]], Hutchinson-Gilford progeria, and poikiloderma with neutropenia.
*   **Neoplasms:** Benign and malignant cutaneous tumors, most frequently pilomatrixomas and pilar cysts, can develop secondary calcification or ossification.

### 2. Metastatic Calcification
This subtype occurs in normal tissue due to abnormal calcium and/or phosphorus metabolism, typically when the serum calcium/phosphorus product exceeds 65 mg/dL.
*   **Endocrinopathies:** Driven by excess [[parathyroid hormone]] in [[Hyperparathyroidism#Primary Hyperparathyroidism|primary hyperparathyroidism]] or [[secondary hyperparathyroidism]] (often secondary to [[Acute renal failure|renal failure]]).
*   **Severe Manifestations:** Can be associated with the life-threatening condition [[calciphylaxis]] (calcific uremic arteriolopathy).

### 3. Idiopathic Calcification
Calcification occurs without underlying tissue damage or systemic metabolic abnormalities.
*   Examples include scrotal calcinosis, subepidermal calcified nodules, tumoral calcinosis, and milia-like idiopathic calcinosis cutis.

### 4. Iatrogenic Calcification
Occurs secondary to medical interventions, most notably following the extravasation of calcium salts such as calcium chloride solution.

---

## Clinical Features

The clinical presentation varies significantly based on the underlying etiology and location:
*   **Morphology:** Manifests as large subcutaneous nodules or white, firm papules that may coalesce.
*   **Distribution:** Often presents as linearly arranged papules centered around the joints. 
*   **Complications:** In conditions like systemic sclerosis and CREST syndrome, these calcium deposits can lead to slow-healing, exquisitely painful ulcers and subsequent [[gangrene]], particularly around the fingertips and knuckles.

---

## Diagnostic Evaluation

*   **Clinical Assessment:** Identification of the characteristic white-to-flesh-colored hard nodules, particularly in a patient with a known autoimmune connective tissue disease.
*   **Laboratory Studies:** Serum calcium, phosphorus, and parathyroid hormone levels must be evaluated to calculate the calcium/phosphorus product and rule out metastatic calcification.
*   **Imaging:** Plain X-rays can identify deep calcifications, revealing classic signs such as a net-like pattern of calcification in cases associated with calciphylaxis.
*   **Histopathology:** Biopsies are utilized to differentiate specific idiopathic conditions like subepidermal calcified nodules or osteoma cutis.

---

## Management and Treatment

The management of calcinosis cutis is notoriously challenging, highly individualized, and dictated by the size, location, and underlying condition driving the calcification. Systemic therapies exhibit variable efficacy, with some patients responding dramatically while others show no improvement.

### Medical and Systemic Interventions
*   **Topical and Intralesional Agents:** Sodium thiosulfate can be applied topically (10–25%) or administered via intralesional injection (12.5 mg/50 mL) to dissolve deposits.
*   **Oral Medications:** Options include [[bisphosphonates]] (alendronate, etidronate, pamidronate), the calcium channel blocker diltiazem (30–180 mg/day), colchicine, [[Warfarin Sodium|warfarin]], and various anti-inflammatory agents.
*   **Immunomodulators:** Tumor necrosis factor inhibitors ([[Immunosuppressants|TNF inhibitors]]), intravenous immune globulin (IVIG), and [[thalidomide]] have been utilized successfully as single agents or in combination regimens.

### Surgical and Procedural Interventions
*   **Surgical Extirpation:** Limited surgical removal or aggressive curettage of calcium deposits around the fingers can provide profound pain relief for patients with CREST syndrome and dermatomyositis.
*   **Lithotripsy:** Extracorporeal shock-wave lithotripsy has been successfully employed to fracture and decrease the size of calcium deposits, resulting in a dramatic reduction in pain.

### 🧠 Mnemonic for Calcinosis Cutis Treatment: **"CALCIUM"**
To remember the diverse therapeutic options for managing difficult calcinosis:
*   **C** - **C**urettage / **C**olchicine
*   **A** - **A**lendronate (and other bisphosphonates)
*   **L** - **L**ithotripsy (extracorporeal shock-wave lithotripsy)
*   **C** - **C**alcium channel blockers (diltiazem)
*   **I** - **I**VIG (intravenous immune globulin)
*   **U** - **U**lcer care and surgical removal
*   **M** - **M**odulators of immunity (TNF inhibitors, thalidomide)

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
