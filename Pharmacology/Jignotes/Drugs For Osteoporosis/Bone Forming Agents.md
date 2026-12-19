---
status: pending
tags: []
subject: Pharmacology
topic: Drugs For Osteoporosis
up: 347
---

# Bone Forming Agents

### Classification of Bone Forming Agents (Anabolic Agents)
Unlike antiresorptive agents (like [[bisphosphonates]] and [[calcitonin]]) that merely check bone breakdown, bone forming agents actively stimulate new [[bone formation]]. These are primarily indicated for severe [[osteoporosis]]. 

The major anabolic agents include:
1. **Parathyroid hormone analogues**: [[Teriparatide]], Abaloparatide.
2. **[[Sclerostin inhibitors]]**: Romosozumab.

---

### 1. Teriparatide
Teriparatide is the prototype and most commonly utilized anabolic agent for osteoporosis. It is a synthetic recombinant preparation comprising the 1–34 amino acid residues of the amino terminal of human parathyroid hormone (PTH). 

#### Mechanism of Action
*   **Intermittent vs. Continuous Administration:** While continuous exposure to high levels of PTH causes [[bone resorption]], **intermittent administration** (once daily) of Teriparatide paradoxically exerts an anabolic effect.
*   **Osteoblastic Stimulation:** Intermittent pulses stimulate osteoblast-mediated new bone formation.
*   The bone forming action predominates over the bone resorbing action, duplicating the anabolic actions of the full-length (1-84) PTH.

> [!warning] Diagram Alert
> Flowchart illustrating how intermittent subcutaneous administration of Teriparatide leads to selective osteoblast activation and increased bone mineral density versus continuous exposure leading to osteoclast activation

#### Pharmacokinetics and Administration
*   **Route:** Subcutaneous injection.
*   **Onset and Half-life:** It acts rapidly (within 2-3 hours) and has a short plasma half-life of approximately 1 hour. 
*   **Dosage constraint:** The high cost and the requirement for daily subcutaneous injections limit its widespread use.

#### Clinical Indications
| Indication | Description/Rationale |
| :--- | :--- |
| **Severe Osteoporosis** | Indicated in severely osteoporotic postmenopausal women and men who are at high risk of fracture, or those with multiple risk factors. |
| **Fracture Prevention** | Highly effective in reducing the risk of both vertebral fractures and non-vertebral fractures. It increases bone mineral density faster and more markedly than [[estrogens]] and bisphosphonates. |
| **Drug-Induced Complications** | Used for managing bisphosphonate induced fractures. |
| **Diagnostic Tool** | Given via intravenous injection to differentiate [[pseudohypoparathyroidism]] from true hypoparathyroidism. If the plasma calcium level fails to rise after injection, the diagnosis is pseudohypoparathyroidism. |

#### Adverse Effects and Limitations
*   **Common Side Effects:** Dizziness, headache, and leg cramps.
*   **Major Risk/Toxicity:** Risk of developing [[osteosarcoma]]. 
*   **Duration Limit:** Treatment with Teriparatide is strictly restricted to a maximum of **2 years**. After completion of the 2-year course, bisphosphonates or other antiresorptive drugs are usually continued to maintain the newly formed bone.

#### Contraindications
*   [[Paget's disease of bone]].
*   Pre-existing hypercalcaemia.

---

### 2. Abaloparatide
*   Like Teriparatide, Abaloparatide is an anabolic PTH-related peptide analogue that binds to the same PTH receptors.
*   Used for the treatment of osteoporosis in postmenopausal women at high risk for osteoporotic fractures.

---

### 3. Romosozumab
*   **Mechanism of Action:** It is a monoclonal antibody that binds to and blocks sclerostin.
*   **Physiological Role:** Sclerostin is an endogenous inhibitor of bone formation. By neutralizing it, Romosozumab removes this inhibitory break, resulting in a dual effect: increasing bone formation while also decreasing bone resorption.
*   **Use:** Employed in the treatment of osteoporosis.

---

### 💡 Mnemonic for Teriparatide

**"TERI-PTH"**
*   **T**wo years maximum duration of therapy
*   **E**xerts bone formation via [[osteoblasts]]
*   **R**ecombinant PTH (1-34 residues)
*   **I**ntermittent dosing is the key (daily subcutaneous)
*   **P**aget's disease is a contraindication
*   **T**rue vs pseudo [[hypoparathyroidism]] diagnosis
*   **H**eadache and Hypercalcaemia are adverse effects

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
