---
status: pending
tags: []
subject: Pharmacology
topic: Drugs For Osteoporosis
up: 343
---

# Recombinant PTH

### Recombinant Parathyroid Hormone (PTH) and Analogues

Recombinant Parathyroid Hormone and its analogues are unique among medications for [[osteoporosis]] because they are **anabolic agents** (bone-forming) rather than antiresorptive agents. Instead of merely slowing down bone breakdown like [[bisphosphonates]], they actively stimulate new bone formation.

#### Mechanism of Action
*   **Intermittent vs. Continuous Exposure:** 
    *   *Continuous* high levels of [[parathyroid hormone]] (as seen in [[hyperparathyroidism]]) lead to increased osteoclast activity and bone resorption. 
    *   *Intermittent* (once-daily) administration of low-dose recombinant PTH selectively stimulates [[osteoblasts]] over [[osteoclasts]]. 
*   This intermittent exposure results in a net increase in bone mineral density (BMD) and improved bone microarchitecture.

> [!warning] Diagram Alert
> flowchart showing the differential effects of continuous versus intermittent parathyroid hormone administration on bone remodeling

#### Key Drugs in this Class
1.  **[[Teriparatide]]**
    *   A synthetic polypeptide consisting of the 1–34 [[amino acid]] residues of the amino-terminal of human parathyroid hormone. 
    *   It duplicates all the actions of the full-length (1–84) endogenous PTH.
2.  **Abaloparatide**
    *   A synthetic analogue of parathyroid hormone-related protein (PTHrP) utilizing the 1–34 amino acid sequence. 

#### Pharmacokinetics & Administration
*   **Route:** Administered via daily subcutaneous injection.
*   **Onset & Duration:** Acts rapidly (within 2-3 hours) with a short plasma half-life (t½ is approximately 1 hour for Teriparatide).
*   **Therapeutic Window:** The maximum recommended duration of therapy is **2 years**. Beyond this period, efficacy may plateau, and prolonged use in animal models has been associated with an increased risk of [[osteosarcoma]]. 
*   **Follow-up Therapy:** Because bone loss resumes rapidly after discontinuing recombinant PTH, patients must be transitioned to an antiresorptive agent (like bisphosphonates or [[denosumab]]) to maintain the newly formed bone.

#### Clinical Indications
*   **Severe Osteoporosis:** Indicated for postmenopausal women and men with severe osteoporosis.
*   **High Fracture Risk:** Specifically utilized for patients who have already suffered osteoporotic fractures or have multiple risk factors for vertebral fractures and non-vertebral fractures.
*   **Treatment Failure:** Used when patients are intolerant to, or fail to respond to, first-line antiresorptive therapies.

#### Diagnostic Use
*   **Teriparatide** is occasionally administered intravenously to differentiate between **true [[hypoparathyroidism]]** and **[[pseudohypoparathyroidism]]**.
    *   *True hypoparathyroidism:* Plasma [[calcium]] levels rise appropriately.
    *   *Pseudohypoparathyroidism:* Target tissues are resistant, so plasma calcium fails to rise.

#### Adverse Effects & Contraindications
*   **Common Side Effects:** 
    *   Dizziness
    *   Headache
    *   Leg cramps
    *   Mild [[hypercalcemia]] and hypercalciuria
*   **Contraindications:**
    *   Pre-existing hypercalcemia
    *   [[Paget's disease of bone]]
    *   History of skeletal radiation therapy or bone malignancies
    *   Unexplained elevation in [[alkaline phosphatase]]

### Drug Summary Table

| Feature | Teriparatide | Abaloparatide |
| :--- | :--- | :--- |
| **Molecule Origin** | Recombinant human PTH (1-34) | Analogue of PTHrP (1-34) |
| **Primary Action** | Stimulates osteoblast activity | Stimulates osteoblast activity |
| **Route** | Subcutaneous injection (daily) | Subcutaneous injection (daily) |
| **Major Limitation** | High cost, daily injections, 2-year max | High cost, daily injections, 2-year max |

### Mnemonic for Teriparatide
**T E R I**
*   **T**wo years maximum duration
*   **E**nhances osteoblasts (Anabolic effect)
*   **R**ecombinant PTH (1-34 fragment)
*   **I**ntermittent dosing is required (once daily)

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
