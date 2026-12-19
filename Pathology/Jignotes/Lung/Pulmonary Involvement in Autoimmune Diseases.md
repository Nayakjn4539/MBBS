---
status: pending
tags: []
subject: Pathology
topic: Lung
up: 522
---

# Pulmonary Involvement in Autoimmune Diseases

[[Autoimmune diseases]] (also referred to as [[Dermatological Signs#Connective Tissue Diseases|connective tissue diseases]] or collagen vascular diseases) frequently involve the [[Examination of the Newborn#Respiratory System|respiratory system]]. The [[Anantomical development of lungs|lungs]] and the pleura are highly susceptible to autoimmune-mediated damage, which most commonly presents as interstitial lung disease (ILD), pleurisy, and pulmonary vascular lesions.

> [!warning] Diagram Alert
> Pathogenesis and microscopic features of interstitial pneumonitis and fibrosis in autoimmune lung disease

### 1.[[Orthopaedics/Jignotes/Joint Disorders/Rheumatoid Arthritis]]] (RA)
Rheumatoid arthritis involves the respiratory system in 30–40% of patients. The pulmonary manifestations are diverse and can significantly impact the patient's prognosis. 
*   **Chronic pleuritis and [[pleural effusion]]:** The most common thoracic manifestation.
*   **Interstitial pneumonitis and interstitial fibrosis:** Presents with progressive dyspnoea and chronic cough.
*   **Follicular bronchiolitis:** Hyperplasia of lymphoid follicles along the bronchioles.
*   **Rheumatoid nodules:** Necrobiotic nodules in the lung parenchyma that may undergo cavitation.
*   **Caplan syndrome (Rheumatoid pneumoconiosis):** A specific condition where patients with RA and occupational exposure to dust (e.g., coal worker's pneumoconiosis or [[silicosis]]) develop rapid, large, fibrotic pulmonary nodules.

> **Mnemonic for RA Lung Involvement: "PIFF"**
> **P**leuritis / Pleural effusion
> **I**nterstitial pneumonitis / fibrosis
> **F**ollicular bronchiolitis
> **F**ibrotic nodules (Caplan syndrome)

### 2. [[Systemic Sclerosis]] ([[Scleroderma]])
This disease is characterized by excessive collagen deposition and microvascular injury. Lung involvement is a leading cause of mortality in these patients.
*   **Diffuse interstitial fibrosis:** The most prominent feature, often leading to a restrictive lung defect and "honeycomb lung" in advanced stages.
*   **Pleural involvement:** Less common than in RA or SLE, but can manifest as fibrotic pleural thickening.
*   **[[Pulmonary hypertension]]:** Occurs due to intimal fibrosis of pulmonary arterioles, often without significant parenchymal fibrosis (especially in the limited cutaneous variant / CREST syndrome).

### 3. [[Systemic Lupus Erythematosus]] (SLE)
Pulmonary involvement is common in SLE and may be acute or chronic, predominantly affecting the serosal membranes.
*   **Pleuritis and pleural effusion:** Present in up to 45% of patients; fluid is typically an exudate.
*   **Transient pulmonary infiltrates:** Fleeting areas of consolidation seen on imaging.
*   **Lupus pneumonitis:** Can be a severe, acute, life-threatening condition presenting with fever, dyspnoea, and alveolar damage, or a chronic fibrosing condition.

### 4. [[Goodpasture Syndrome]]
An autoimmune disorder triggered by anti-GBM antibodies targeting the non-collagenous domain of the alpha-3 chain of type IV collagen.
*   **Pulmonary capillaritis:** Leads to recurrent alveolar hemorrhage and [[haemoptysis]].
*   **Haemosiderin-laden macrophages:** Found in the alveolar spaces due to repeated bleeding.

### 5. [[Wegener Granulomatosis]] ([[Granulomatosis with Polyangiitis]])
A systemic necrotizing vasculitis strongly associated with c-ANCA (anti-proteinase 3 antibodies).
*   **Necrotizing granulomas:** Irregular, cavitating lesions in the lung parenchyma and [[upper respiratory tract]].
*   **Focal necrotizing granulomatous vasculitis:** Affects small to medium-sized pulmonary vessels.

### Summary Table: Autoimmune Diseases and Lung Pathology

| Autoimmune Disease | Key Pulmonary Manifestations |
| :--- | :--- |
| **Rheumatoid Arthritis** | Pleuritis, interstitial fibrosis, follicular bronchiolitis, Caplan syndrome |
| **Systemic Sclerosis** | Diffuse interstitial fibrosis, pulmonary hypertension |
| **Systemic Lupus Erythematosus** | Pleuritis (very common), transient infiltrates, lupus pneumonitis |
| **Goodpasture Syndrome** | Pulmonary capillaritis, alveolar hemorrhage |
| **Wegener Granulomatosis** | Necrotizing granulomas, cavitating lung lesions, granulomatous vasculitis |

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
