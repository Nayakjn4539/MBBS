---
status: pending
tags: []
subject: Biochemistry
topic: Acid Base Balance
up: 641
---

# Respiratory Alkalosis

### Definition
Respiratory Alkalosis (also known as primary carbonic acid deficit) is an acid-base disturbance characterized by a primary decrease in blood carbonic acid ($H_2CO_3$) and a low partial pressure of carbon dioxide ($pCO_2$), which leads to an elevation in blood pH above 7.45. It is exclusively caused by alveolar hyperventilation that washes out $CO_2$ faster than it is produced by cellular metabolism.

### Etiology (Causes)
The underlying abnormality is the excessive elimination of $CO_2$ by the lungs. This can be triggered by direct stimulation of the respiratory center or via hypoxia-driven hyperventilation. 

**1. Central Stimulation of the Respiratory Center**
*   **Psychogenic:** Severe anxiety, hysteria, or emotional stress.
*   **Central Nervous System (CNS) Disorders:** [[Acute Bacterial Meningitis|Meningitis]], [[Rabies\|encephalitis]], brain trauma, and tumors.
*   **Drugs & Toxins:** [[Salicylate poisoning and Management#Salicylate Poisoning|Salicylate poisoning]] (Aspirin toxicity directly stimulates the respiratory center in its early stages before progressing to metabolic acidosis).
*   **Hypermetabolic States:** Hyperpyrexia (high fever), thyrotoxicosis, or hot baths.

**2. Hypoxia-Driven Hyperventilation (Reduced Alveolar-Respiratory Function)**
*   **High Altitudes:** Low atmospheric oxygen tension (anoxic anoxemia) stimulates hyperpnea.
*   **Cardiopulmonary Conditions:** Congestive heart failure, severe anemia, or pulmonary embolism (early stages).

**3. Iatrogenic and Other Causes**
*   **Mechanical Ventilation:** Injudicious use or improper settings of mechanical respirators leading to overventilation.
*   **Systemic Conditions:** Hepatic coma and gram-negative [[Sepsis|septicemia]].

> **Mnemonic for Causes of Respiratory Alkalosis:** **"HYPER"**
> **H** - High altitude / Hysteria
> **Y** - Yikes! (Severe anxiety / Pain)
> **P** - Poisons (Salicylates early phase) / Pregnancy
> **E** - Encephalitis / Elevated temperature (fever)
> **R** - Respirator overventilation

### Pathophysiology & Mechanism
1.  **Primary Defect:** Hyperventilation leads to excessive exhalation of $CO_2$.
2.  **Chemical Shift:** The depletion of $CO_2$ lowers the concentration of $H_2CO_3$ in the blood.
3.  **Ratio Imbalance:** The normal $[HCO_3^-]/[H_2CO_3]$ ratio of 20:1 is increased due to the denominator dropping.
4.  **Alkalemia:** The elevated ratio results in a rise in blood pH (pH > 7.45).

> [!warning] Diagram Alert
> Flowchart illustrating the pathogenesis and compensatory mechanisms of Respiratory Alkalosis

### Compensatory Mechanisms
The body attempts to restore the $[HCO_3^-]/[H_2CO_3]$ ratio back to 20:1 through renal and respiratory adjustments. 

**1. Renal Compensation (Primary & Most Effective)**
Because the respiratory system is the source of the problem, the kidneys take the primary role in compensation (taking days to reach maximum efficiency). The kidneys adapt by conserving $H^+$ and excreting excess base:
*   **Decreased $H^+$ Secretion:** Reduced $pCO_2$ leads to decreased $H^+$-$Na^+$ exchange in the renal tubules.
*   **Decreased [[Bicarbonate Buffer|Bicarbonate]] Reabsorption:** Because less $H^+$ is secreted, less $HCO_3^-$ is reabsorbed, leading to increased urinary excretion of $HCO_3^-$.
*   **Decreased [[Ammonia]] ($NH_3$) Formation:** Reduced excretion of $NH_4^+$.
*   **Decreased Titratable Acidity:** Urine becomes alkaline.
*   **Chloride Retention:** $Cl^-$ is retained in the blood to maintain electrical neutrality as bicarbonate is excreted. 

**2. Respiratory Compensation (Secondary)**
High pH and low $pCO_2$ normally depress the respiratory center, attempting to induce hypoventilation to retain $CO_2$. However, this is usually ineffective or only partial, because the primary pathological stimulus (e.g., CNS disease, hypoxia) typically overrides the compensatory drive to hypoventilate.

### Biochemical Characteristics (Lab Findings)

| Parameter | Uncompensated Phase | Fully Compensated Phase |
| :--- | :--- | :--- |
| **Blood pH** | **Increased** ( > 7.45) | **Normal** (7.35 - 7.45) |
| **$pCO_2$ & $[H_2CO_3]$** | **Decreased** (Primary defect) | **Decreased** |
| **Plasma Bicarbonate ($[HCO_3^-]$)**| Normal or slightly decreased | **Decreased** (Renal compensation) |
| **$[HCO_3^-]$ : $[H_2CO_3]$ Ratio** | **Increased** ( > 20:1) | **Normal** (20:1) |
| **Total $CO_2$ Content** | Decreased | Decreased |
| **Urine pH** | Normal | **Alkaline** |

### Clinical Manifestations & Complications
*   **Tetany**: Alkalosis increases the binding of calcium to plasma proteins (like [[albumin]]), leading to a dangerous drop in **ionized calcium**. This [[hypocalcemia]] presents as neuromuscular hyperexcitability, tingling, numbness, carpopedal spasms, and positive Chvostek's/Trousseau's signs.
*   **[[Hypokalemia]]**: Extracellular potassium ($K^+$) shifts into the cells in exchange for hydrogen ions ($H^+$) exiting the cells to buffer the alkalemia. Renal excretion of potassium is also increased.
*   **Neurological Symptoms**: Lightheadedness, dizziness, confusion, and syncope (due to $CO_2$ depletion causing cerebral vasoconstriction and reduced cerebral blood flow).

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
