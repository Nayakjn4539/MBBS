---
status: pending
tags: []
subject: Pathology
topic: Bones, Joints, Soft Tissue Tumours
up: 986
---

# Superficial Fibromatoses

*Please note: The provided sources primarily mention the classification of soft tissue tumours and list "palmar and plantar fibromatoses" in the index. The detailed clinical and pathological descriptions of the specific types below are drawn from external medical knowledge to provide a comprehensive and exam-ready response. You may want to independently verify this information.*


### Definition and Overview
Superficial fibromatoses are a group of non-metastasizing, fibroblastic proliferations characterized by the formation of nodular or broad bands of fibrous tissue. 
* They arise from the mesoderm (the embryological origin of all soft tissues except peripheral nerves).
* They are relatively benign and slow-growing compared to deep fibromatoses (like the desmoid tumour, which is locally destructive and infiltrative), but they can cause significant local deformity and tissue contractures.
* They are more common in males and are frequently bilateral.

### General Morphologic Features
* **Gross Appearance:** Present as firm, poorly circumscribed, small nodular masses with a grey-white cut surface. 
* **Microscopic Features:** Composed of mature, uniform spindle-shaped fibroblasts separated by dense, abundant extracellular collagen. They lack malignant features such as marked pleomorphism, high mitotic activity, or necrosis (which differentiates them from malignant counterparts like fibrosarcoma).

> [!warning] Diagram Alert
> flowchart showing the classification of fibromatoses into superficial and deep types with their respective subtypes

### Subtypes of Superficial Fibromatoses

#### 1. Palmar Fibromatosis (Dupuytren Contracture)
* **Site:** Involves the palmar fascia (aponeurosis) of the hand.
* **Clinical Presentation:**
  * Presents as an irregular, nodular thickening on the palmar surface.
  * Over time, it causes puckering and dimpling of the overlying skin.
  * Results in a progressive flexion contracture, most commonly affecting the fourth digit (ring finger) and fifth digit (little finger).
* **Risk Factors:** Strongly associated with older age, manual labor, [[diabetes mellitus]], alcohol abuse, and genetic predisposition.

#### 2. Plantar Fibromatosis (Ledderhose Disease)
* **Site:** Involves the plantar fascia of the foot.
* **Clinical Presentation:**
  * Presents as firm, irregular subcutaneous nodules on the medial aspect of the plantar arch.
  * Unlike palmar fibromatosis, flexion contractures of the toes are very rare.
  * Often bilateral and may occur in younger patients.

#### 3. Penile Fibromatosis ([[Peyronie Disease]])
* **Site:** Involves the tunica albuginea of the penis (the fibrous sheath surrounding the corpora cavernosa).
* **Clinical Presentation:**
  * Presents as a palpable induration or fibrous mass on the dorsolateral aspect of the penis.
  * Causes abnormal curvature of the penis, which can lead to painful erections and difficulty in sexual intercourse.
  * Can be associated with palmar or plantar fibromatosis in the same patient.

### Comparison Table: Superficial Fibromatoses

| Feature | Palmar Fibromatosis | Plantar Fibromatosis | Penile Fibromatosis |
| :--- | :--- | :--- | :--- |
| **Eponym** | Dupuytren contracture | Ledderhose disease | Peyronie disease |
| **Location** | Palmar aponeurosis | Plantar aponeurosis | Tunica albuginea |
| **Key Presentation** | Flexion contracture of 4th/5th digits | Nodules on sole of foot | Penile curvature, painful erection |
| **Contracture Risk** | Very High | Rare | N/A (Curvature instead) |

### Mnemonic for Superficial Fibromatoses

**"3 P's of Superficial Fibromatosis"**
* **P**almar (Dupuytren contracture)
* **P**lantar (Ledderhose disease)
* **P**enile (Peyronie disease)

### Management Principles
* **Observation:** Preferred for mild, asymptomatic cases.
* **Medical Intervention:** Local injection of [[Topical and Systemic Corticosteroids|corticosteroids]] or collagenase (e.g., collagenase clostridium histolyticum) to break down the fibrous bands.
* **Surgical Intervention:** Fasciectomy or complete excision of the fibrous band is indicated in advanced stages causing severe contracture or functional impairment. Local recurrences are common post-excision due to their infiltrative nature.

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
