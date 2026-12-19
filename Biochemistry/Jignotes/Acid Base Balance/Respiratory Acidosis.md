---
status: pending
tags: []
subject: Biochemistry
topic: Acid Base Balance
up: 640
---
# Respiratory Acidosis

Respiratory Acidosis is a primary clinical state characterized by a drop in [[Acid Base Equillibrium|blood pH]] due to the accumulation of carbon dioxide ($CO_2$) in the blood, which results in a primary excess of carbonic acid ($H_2CO_3$). 

#### Pathophysiology and Biochemical Mechanism
Normally, the ratio of bicarbonate to carbonic acid ($[HCO_3^-]/[H_2CO_3]$) in the blood is maintained at 20:1, which keeps the blood pH at approximately 7.4. 
*   When there is a failure to eliminate $CO_2$ through the [[Anantomical development of lungs|lungs]] (i.e., hypoventilation), $pCO_2$ rises in the arterial blood.
*   The excess $CO_2$ combines with water to form carbonic acid, leading to a disproportionate increase in the denominator of the buffer ratio.
*   This lowers the $[HCO_3^-]/[H_2CO_3]$ ratio below 20:1, resulting in a drop in blood pH (acidemia).

> [!warning] Diagram Alert
> Flowchart demonstrating the pathogenesis and renal compensatory mechanisms in Respiratory Acidosis

#### Causes of Respiratory Acidosis
The underlying abnormality is always a decreased elimination of $CO_2$ in the pulmonary alveoli. This is typically brought on by conditions that depress or obstruct ventilation.

*   **Depression of the Respiratory Center**: Overdose of [[sedatives]] or narcotics (e.g., [[morphine]], [[barbiturates]]), brain trauma, brain tumors, or central nervous system infections like meningitis and [[Rabies|encephalitis]].
*   **Airway Obstruction and Pulmonary Diseases**: Severe asthma (status asthmaticus), chronic obstructive pulmonary disease ([[Chronic Bronchitis\|COPD]]), [[emphysema]], bronchopneumonia, and [[Hemodynamic Pulmonary Edema|pulmonary edema]].
*   **Loss of Ventilatory Function (Neuromuscular/Chest Wall)**: Paralysis of respiratory muscles (e.g., bulbar polio), chest wall deformities, tension pneumothorax, or loss of lung elasticity.
*   **Inadequate Pulmonary Blood Flow**: Severe [[congenital heart disease]] or Ayerza's disease.
*   **Environmental Factors**: Breathing air with abnormally high $CO_2$ concentrations or rebreathing from a closed space.

> **Mnemonic for Causes of Respiratory Acidosis: "COPD"**
> *   **C** – **C**NS depression (drugs, trauma, infections)
> *   **O** – **O**bstruction of airways (asthma, COPD)
> *   **P** – **P**neumonia and Pulmonary defects (fibrosis, edema)
> *   **D** – **D**eformities of chest wall & neuromuscular paralysis

#### Clinical Features
*   **Neurological symptoms**: Decreased respiratory rate, confusion, lethargy, and [[coma]] in severe cases.
*   **Cardiovascular symptoms**: [[Hypercapnia]] leads to peripheral vasodilation, [[tachycardia]], [[Postural Hypotension|hypotension]], and tremors.

#### Compensatory Mechanisms
Since the primary defect lies within the lungs (respiratory system), compensation is almost entirely reliant on the kidneys (renal mechanism) and intracellular buffers.

1.  **Renal Compensation (Primary mechanism)**: 
    *   **Increased Acid Excretion**: The renal tubular cells increase the secretion of $H^+$ in exchange for $Na^+$. These $H^+$ ions are excreted primarily as ammonium ions ($NH_4^+$) and titratable acidity (e.g., $NaH_2PO_4$).
    *   **Bicarbonate Generation and Retention**: For every $H^+$ excreted, a new bicarbonate ion ($HCO_3^-$) is generated and reabsorbed into the blood, adding to the alkali reserve to help buffer the excess acid.
2.  **Blood Buffers**: Excess carbonic acid is acutely buffered by intracellular systems, mainly [[hemoglobin]] and intracellular proteins, causing a slight initial rise in bicarbonate.

#### Laboratory Findings & Arterial Blood Gas (ABG) Analysis

| Phase | Blood pH | $pCO_2$ ($H_2CO_3$) | $HCO_3^-$ | Ratio ($HCO_3^-$ : $H_2CO_3$) |
| :--- | :--- | :--- | :--- | :--- |
| **Uncompensated** | Decreased ($\downarrow$) | Increased ($\uparrow$) | Normal (or slightly $\uparrow$) | Decreased (< 20:1) |
| **Partially Compensated** | Decreased ($\downarrow$) | Increased ($\uparrow\uparrow$) | Increased ($\uparrow\uparrow$) | Decreased (< 20:1) |
| **Fully Compensated** | Normal | Increased ($\uparrow\uparrow$) | Increased ($\uparrow\uparrow$) | Normal (= 20:1) |

*(Note: In fully compensated respiratory acidosis, the total $CO_2$ content is very high, but the 20:1 ratio and normal pH are maintained due to proportionate elevations in both acid and base.)*

#### Acute vs. Chronic Compensation Limits
The extent of renal compensation differs depending on how rapidly the respiratory acidosis develops:
*   **Acute Respiratory Acidosis**: Renal compensation has not fully set in. Expect bicarbonate to increase by only **1 mmol/L** for every 10 mm Hg rise in $pCO_2$.
*   **Chronic Respiratory Acidosis**: Renal mechanisms are fully active. Expect bicarbonate to increase by **3.5 mmol/L** for every 10 mm Hg rise in $pCO_2$. 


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
