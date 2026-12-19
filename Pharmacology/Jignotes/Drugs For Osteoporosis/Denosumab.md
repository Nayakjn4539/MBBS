---
status: pending
tags: []
subject: Pharmacology
topic: Drugs For Osteoporosis
up: 346
---

# Denosumab

### Overview
Denosumab is a novel, recombinant human monoclonal antibody utilized primarily as an antiresorptive agent in the management of [[osteoporosis]] and other disorders of bone remodeling. Unlike traditional [[bisphosphonates]] that bind directly to the bone matrix, Denosumab targets the cellular signaling pathway responsible for the differentiation and activation of bone-resorbing cells.

### Mechanism of Action
> [!warning] Diagram Alert
> mechanism of action of denosumab showing rankl inhibition and prevention of osteoclast activation

The primary mechanism of Denosumab involves the modulation of the RANKL/RANK/OPG signaling pathway:
*   **Target Binding:** Denosumab binds with highly specific, high affinity to RANKL (Receptor Activator of Nuclear factor Kappa-B Ligand).
*   **Physiological Mimicry:** It effectively mimics the action of osteoprotegerin (OPG), which is the body's natural physiological inhibitor of RANKL.
*   **Receptor Blockade:** By neutralizing RANKL, the drug prevents it from binding to its cognate receptor, RANK, located on the surface of precursor and mature [[osteoclasts]].
*   **Effect on Bone:** This blockade prevents osteoclast formation, maturation, and activation. 
*   **Net Result:** The profound inhibition of osteoclasts leads to a marked decrease in [[bone resorption]], a reduction in bone turnover markers, and a subsequent increase in bone mineral density (Bone mineral density).

### Clinical Indications and Dosage

Denosumab is generally reserved for patients who are at a high risk of fracture or for whom oral bisphosphonates are either contraindicated or not tolerated. 

| Clinical Indication | Target Patient Population | Route & Dosage |
| :--- | :--- | :--- |
| **Postmenopausal Osteoporosis** | Women at high risk of fracture | 60 mg via subcutaneous injection every 6 months |
| **Male Osteoporosis** | Men at high risk of fracture | 60 mg via subcutaneous injection every 6 months |
| **Treatment-Induced Bone Loss** | Patients undergoing hormone ablation therapy for prostate cancer or [[breast cancer]] | 60 mg via subcutaneous injection every 6 months |
| **Bone Metastases** | Patients with solid tumours to prevent skeleton-related adverse events | Administered more frequently (usually monthly) |

### Adverse Effects
While generally effective, Denosumab is associated with several systemic and localized adverse reactions:

*   **Gastrointestinal:** Altered bowel habit, presenting as either [[diarrhoea]] or [[constipation]].
*   **Respiratory:** Dyspnoea.
*   **Metabolic & Electrolyte:** Hypocalcaemia and hypophosphataemia.
*   **Immunological:** Increased susceptibility to infections, including respiratory infection, ear infection, and [[cellulitis]].
*   **Dermatological:** Rash.
*   **Musculoskeletal (Rare but Severe):** 
    *   Osteonecrosis of the jaw.
    *   Atypical femur fractures (fractures of the femoral shaft).

**Mnemonic to remember Denosumab Adverse Effects:**
**CHORD**
*   **C**ellulitis / **C**onstipation
*   **H**ypocalcaemia / **H**ypophosphataemia
*   **O**steonecrosis of the jaw
*   **R**espiratory infections / **R**ash
*   **D**iarrhoea / **D**yspnoea

### Contraindications and Precautions

**Pre-treatment Requisites:**
1.  **Electrolyte Correction:** Any existing calcium deficiency or [[Osteomalacia and Rickets|vitamin D deficiency]] must be fully corrected prior to the initiation of therapy. Denosumab is strictly contraindicated in the setting of preexisting hypocalcaemia.
2.  **Dental Clearance:** To mitigate the severe risk of osteonecrosis of the jaw, patients must undergo a thorough dental evaluation, and all necessary dental work must be completed before starting the medication.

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
