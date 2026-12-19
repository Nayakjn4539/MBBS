---
status: pending
tags: []
subject: Gynaecology
topic: Palliative Care For Gynaecological Cancers
up: 319
---

### Tumour Cell Kinetics

**Tumour cell kinetics** refers to the study of the rate of growth of a Tumor and the cellular processes that contribute to its proliferation and death. Understanding kinetics is fundamental to designing [[Germ cell tumours of ovary#Chemotherapy|Chemotherapy]] regimens, particularly in the palliative setting where the goal is often symptom control and life extension rather than cure.

### The Cell Cycle

The life history of a cell is divided into specific phases known as the **cell cycle**. Chemotherapeutic agents are often classified based on where they interrupt this cycle.

> [!warning] Diagram Alert
> A circular diagram representing the Cell Cycle showing phases G0, G1, S, G2, and M

| Phase | Name | Description | Sensitivity to Chemo |
| :--- | :--- | :--- | :--- |
| **G0** | Resting Phase | Quiescent cells that are not actively dividing. They serve as a reservoir for tumor regrowth. | Resistant (Refractory) |
| **G1** | Gap 1 (Post-mitotic) | Enzymes and proteins needed for DNA synthesis are produced. | Variable |
| **S** | Synthesis | **DNA replication** occurs. The chromosomal content doubles. | Highly Sensitive (e.g., [[Antimetabolites]]) |
| **G2** | Gap 2 (Pre-mitotic) | RNA and protein synthesis continues; repair of DNA errors. | Sensitive (e.g., Bleomycin) |
| **M** | Mitosis | Cell division occurs (Prophase, Metaphase, Anaphase, Telophase). | Highly Sensitive (e.g., [[Taxanes]], [[Vinca Alkaloids]]) |

*   **Note:** Dividing cells are vulnerable to cytotoxic drugs, whereas cells in the G0 phase are generally resistant to chemotherapy but can re-enter the cycle, leading to recurrence.

---

### Principles of Tumour Growth

#### 1. Growth Fraction
*   The **growth fraction** is the ratio of the number of proliferating cells to the total number of cells in the tumor mass.
*   **Significance:** Chemotherapy is most effective when the growth fraction is high (many cells are dividing).
*   In advanced gynecological cancers requiring palliative care, the growth fraction may be lower due to the large volume of the tumor, making them less responsive to Cell cycle-specific agents.

#### 2. Tumor Doubling Time
*   The time required for a tumor to double in volume.
*   It depends on:
    *   The cell cycle duration.
    *   The growth fraction.
    *   The rate of cell loss (apoptosis/necrosis).
*   **Clinical Pearl:** In general, tumors with short doubling times (e.g., High-grade serous carcinoma or Germ cell tumors) are more aggressive but more responsive to chemotherapy compared to slow-growing tumors.

#### 3. Cell Loss Factor
*   Not all cells produced survive. Cell loss occurs due to:
    *   **Apoptosis** (Programmed cell death).
    *   **Necrosis** (due to poor blood supply in bulky tumors).
    *   Exfoliation (e.g., into the peritoneal cavity in [[Ovarian Cancer]]).

---

### The Gompertzian Growth Model

Tumor growth is not linear; it follows a **Gompertzian curve**.

*   **Early Phase:** Growth is exponential. The tumor is small, vascularization is good, and the growth fraction is high.
*   **Plateau Phase:** As the tumor enlarges, the growth rate slows down.
    *   **Reasons:** Limited nutrients, hypoxia, waste accumulation, and limited space.
    *   **Palliative Context:** Patients presenting for palliative care often have bulky, advanced disease. These tumors are often in the "plateau phase" of the curve.
*   **Implication:** Bulky tumors have a lower percentage of dividing cells and a higher percentage of G0 cells, making them relatively resistant to chemotherapy.

> [!warning] Diagram Alert
> Graph showing the Gompertzian Growth Curve. X-axis: Time, Y-axis: Tumor Mass. Shows rapid initial rise (exponential) followed by a flattening plateau.

---

### Implications for Palliative Chemotherapy

In gynecological oncology, understanding kinetics helps in selecting agents for palliative care to control symptoms and slow progression.

#### 1. Fractional Cell Kill Hypothesis
*   Chemotherapy kills a **constant fraction** (percentage) of cells, not a constant number.
*   *Example:* A treatment killing 99.9% of cells in a 10^9 cell tumor still leaves 10^6 cells.
*   **Palliative Goal:** In palliative care, the aim is to reduce the tumor burden (cytoreduction) to relieve symptoms (e.g., bowel obstruction in Ovarian cancer) rather than achieving zero tumor burden.

#### 2. Drug Classification based on Kinetics

*   **Cell Cycle-Specific (CCS) Agents:**
    *   Effective only against replicating cells.
    *   **Examples:** [[Methotrexate]] (S-phase), [[Paclitaxel]] (M-phase).
    *   **Usage:** Best for tumors with a high growth fraction or used in frequent/continuous dosing schedules.

*   **Cell Cycle-Non-Specific (CCNS) Agents:**
    *   Effective against both replicating and resting (G0) cells (though more effective in cycling cells).
    *   **Examples:** [[Alkylating agents]] (e.g., [[Carboplatin]], [[Cisplatin]]).
    *   **Usage:** Effective in bulky, slow-growing tumors often seen in the palliative setting.

#### 3. The Role of Cytoreductive Surgery
*   **Debulking:** In advanced Ovarian cancer, removing large tumor masses (cytoreduction) shifts the remaining residual tumor cells from the "plateau phase" back into the "exponential growth phase".
*   **Recruitment:** This recruits G0 cells back into the cell cycle, making the residual disease more sensitive to postoperative chemotherapy.

---

### Mechanisms of Resistance in Palliative Care

Resistance is a major hurdle in palliative management.

1.  **Goldie-Coldman Hypothesis:** The probability of a tumor containing resistant clones depends on its size. Larger tumors (common in palliative scenarios) are statistically more likely to have developed intrinsic drug resistance due to spontaneous mutations.
2.  **Hypoxia:** Large necrotic tumors have poor vascularity. Drugs cannot reach the center of the tumor, and hypoxic cells are resistant to [[Breast - Radiotherapy|Radiotherapy]] and some chemotherapy.

---

### Mnemonic for Cell Cycle Phases

**"Go Sally Go! Make Children"**

*   **G**1 (Growth 1)
*   **S** (Synthesis of DNA)
*   **G**2 (Growth 2)
*   **M** (Mitosis)
*   **C** (Cytokinesis - cell division)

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
