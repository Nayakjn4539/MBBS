---
status: pending
tags: []
subject: Pharmacology
topic: Hormones Affecting Calcium Balance
up: 337
---

# Calcitonin

> [!warning] Diagram Alert
> Flowchart showing the hormonal regulation of plasma calcium levels by Calcitonin, Parathormone (PTH), and Calcitriol, illustrating their respective sites of action on bone, intestine, and kidneys.

### 1. Introduction and Origin
*   **Source:** Calcitonin is a peptide hormone secreted by the **[[parafollicular cells]]** (also known as C cells) of the **[[thyroid gland]]**.
*   **Primary Role:** It functions alongside **parathormone (PTH)** and **[[Vitamins (Fat Soluble - A, D, E, K)|calcitriol]]** (active [[Vitamin D]]) to precisely regulate the **plasma calcium level** and **[[phosphate homeostasis]]**. 
*   **General Action:** It acts as a relatively weak **hypocalcaemic drug** that lowers elevated serum calcium. 

### 2. Clinical Uses & Indications
Calcitonin is utilized therapeutically and diagnostically for specific bone and calcium-related metabolic disorders. 

#### A. Hypercalcaemic States
*   **Conditions:** Useful in cases of [[hyperparathyroidism]], hypervitaminosis D, osteolytic bony metastasis, and **hypercalcaemia of malignancy**.
*   **Onset:** It acts rapidly within 4 hours of administration, and the response peaks at 48 hours.
*   **Synergistic Use:** Often used to initially supplement **[[bisphosphonates]] (BPNs)** in emergencies, because bisphosphonates take 24–48 hours to exhibit their full effect.
*   **Additional Benefit:** It effectively relieves associated **bone pain**.

#### B. Postmenopausal Osteoporosis
*   **Formulation:** Administered as a **nasal spray** formulation.
*   **Efficacy:** Increases **bone mineral density** in menopausal women and reduces the incidence of vertebral fractures (though it does not significantly reduce nonvertebral fractures). It is less effective than bisphosphonates or [[hormone replacement therapy]].
*   *Note on Guidelines:* British guidelines no longer recommend its long-term use for postmenopausal osteoporosis due to a potential risk of **malignancy** outweighing the benefits.

#### C. [[Paget's Disease of Bone|Paget's Disease]]
*   Used as an adjuvant or second-line drug (where bisphosphonates are preferred).
*   Produces clinical improvement for a few months, but therapeutic resistance commonly develops due to the production of neutralizing **[[antibodies]]**.

#### D. Diagnostic Use
*   **Medullary carcinoma of the thyroid**: Because this specific tumor arises from the calcitonin-producing parafollicular cells, the detection of abnormally high blood levels of calcitonin serves as a highly specific diagnostic marker.

### 3. Dosage and Administration

| Indication | Route | Standard Dosage | Special Notes |
| :--- | :--- | :--- | :--- |
| **Hypercalcaemia** | IM / SC | 4–8 IU/kg every 6–12 hours for 2 days | Fast onset (4 hours); refractoriness develops after 48 hours. |
| **Emergency Hypercalcaemia** | IV Infusion | 5–10 IU/kg diluted in 500 ml saline | Infuse slowly over 6 hours. |
| **Postmenopausal Osteoporosis** | Nasal Spray | 200 IU per actuation | One spray in an alternate nostril daily. |
| **Paget's disease** | IM / SC | 100 IU daily or on alternate days | Second-line to BPNs; watch for antibody-mediated resistance. |
| **General range** | IM / SC | 50–100 IU/day or 16–32 IU/kg/day | Adjust based on condition. |

### 4. Adverse Effects and Limitations
*   **Refractoriness / Tachyphylaxis:** Effectiveness typically peaks at 48 hours, after which the patient may develop refractoriness to the hypocalcaemic effects.
*   **Immune Response:** Long-term systemic administration (as in Paget's disease) can provoke the formation of **antibodies**, leading to drug resistance.
*   **Risk of Malignancy:** Long-term use (e.g., via nasal spray for osteoporosis) has been associated with an increased risk of malignancies, leading to its removal from certain treatment guidelines.

### 5. Quick Review Mnemonic

**Mnemonic:** "**C**alcitonin puts calcium **IN** to the bone." (Reminds you that it decreases serum calcium and promotes bone storage).
For the clinical uses, remember **HOPE**:
*   **H** - **Hypercalcaemia** (Malignancy, Hyperparathyroidism)
*   **O** - **[[Osteoporosis]]** (Postmenopausal)
*   **P** - **Paget's Disease**
*   **E** - **Emergency** calcium lowering (adjunct to bisphosphonates)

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
