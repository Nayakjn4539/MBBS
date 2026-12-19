---
status: pending
tags: []
subject: Pharmacology
topic: Hormones Affecting Calcium Balance
up: 334
---

# Teriparatide

**Overview and Chemistry**
*   **Teriparatide** is a synthetic, recombinant preparation consisting of the first 34 amino acid residues (1–34) of the amino-terminal of human **[[parathyroid hormone]]** (hPTH).
*   It effectively duplicates all the physiological actions of the full-length (1-84 amino acid) endogenous **parathyroid hormone**.

---

### **Mechanism of Action**
Unlike antiresorptive agents (e.g., **[[bisphosphonates]]**, **[[estrogens]]**) which only check bone resorption, **teriparatide** is a unique **anabolic bone agent** that actively stimulates *new bone formation*.

*   **Intermittent vs. Continuous Administration:**
    *   *Intermittent exposure* (e.g., once-daily subcutaneous injection) produces a fast, short-lasting action (2-3 hours) where the bone-forming action (via activation of **[[osteoblasts]]**) overwhelmingly predominates over the bone-resorbing action. 
    *   *Chronically elevated* exposure (continuous) would conversely enhance bone resorption (catabolic effect) via recruitment and differentiation of **[[osteoclasts]]**. 

> [!warning] Diagram Alert
> flowchart showing the differential effects of intermittent vs. continuous administration of parathyroid hormone on bone remodeling

---

### **Pharmacokinetics and Administration**
*   **Route of Administration:** Subcutaneous (s.c.) injection. 
*   **Dosing Frequency:** Administered once daily.
*   **Half-life (t½):** Has a very short plasma half-life of approximately 1 hour following s.c. injection.
*   **Limitations:** Its clinical utility is somewhat limited by its high cost and the inconvenience of requiring daily s.c. injections.

---

### **Clinical Indications**

#### 1. **[[Osteoporosis]]**
*   Indicated for the treatment of severe **osteoporosis** in postmenopausal women at high risk for fractures, as well as in osteoporotic men.
*   Particularly justified for patients who have already suffered osteoporotic fractures or possess multiple fracture risk factors.
*   **Efficacy:** Clinically shown to be equally or more effective than **estrogens** and **bisphosphonates** in rapidly increasing **bone mineral density** and significantly reducing the risk of both vertebral and non-vertebral fractures. 
*   *Therapeutic Guideline:* Treatment with **teriparatide** is **not recommended beyond 2 years**. After the 2-year course is completed, maintenance therapy with **bisphosphonates** is usually continued to preserve the newly formed bone.

#### 2. **Diagnostic Use**
*   Used intravenously to differentiate between true **[[hypoparathyroidism]]** and **[[pseudohypoparathyroidism]]**.
*   *Interpretation:* If **teriparatide** is administered i.v. and the **plasma calcium** level fails to rise, it confirms the diagnosis of **pseudohypoparathyroidism** (target tissue resistance to PTH).

---

### **Adverse Effects & Contraindications**

| Category | Key Points |
| :--- | :--- |
| **Common Side Effects** | Dizziness, headache, and leg cramps. |
| **Severe Risks** | Associated with a risk of developing **[[osteosarcoma]]** (bone cancer). |
| **Contraindications** | Strictly contraindicated in patients with pre-existing **hypercalcaemia** and **[[Paget's Disease of Bone\|Paget's disease]]** of the bone. |

#### **Mnemonic to remember Teriparatide Adverse Effects & Contraindications:**
Think of the word **CHOP** to remember when to stop or watch out for Teriparatide:
*   **C** - **C**ramps (leg cramps)
*   **H** - **H**eadache & **H**ypercalcaemia (Contraindicated)
*   **O** - **O**steosarcoma risk (Limit use to max 2 years)
*   **P** - **P**aget's disease (Contraindicated)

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
