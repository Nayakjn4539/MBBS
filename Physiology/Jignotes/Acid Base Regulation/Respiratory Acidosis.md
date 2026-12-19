---
status: pending
tags: []
subject: Physiology
topic: Acid Base Regulation
up: 381
---

# Respiratory Acidosis

### Pathophysiology
Respiratory acidosis is a primary acid-base disorder characterized by an accumulation of carbon dioxide ($CO_2$) in the blood, leading to a drop in [[Acid Base Equillibrium|blood pH]]. 
*   **Primary Alteration:** An elevation in arterial carbon dioxide partial pressure ($PaCO_2$) above the normal range (greater than 40-45 mm Hg), a condition known as [[hypercapnia]].
*   **Mechanism:** Any short-term or chronic decrease in [[alveolar ventilation]] (ie, hypoventilation) prevents the adequate exhalation of $CO_2$. 
*   **Chemical Reaction:** Retained $CO_2$ is in equilibrium with carbonic acid ($H_2CO_3$), which rapidly dissociates to form [[Chemical acid-base buffer systems|hydrogen ions]] ($H^+$) and bicarbonate ions ($HCO_3^-$), thereby lowering the pH. 

> [!warning] Diagram Alert
> flowchart showing the pathophysiology of respiratory acidosis from hypoventilation to hypercapnia and increased hydrogen ion concentration
```mermaid
graph TD
    A["<b>Hypoventilation</b><br><i>Causes: CNS depression (e.g., narcotics, sedatives), COPD/Asthma,<br>neuromuscular weakness, airway obstruction, chest wall deformities</i>"] --> B["<b>Decreased Alveolar Ventilation</b><br><i>Failure to eliminate CO2 to match metabolic production</i>"]
    B --> C["<b>Hypercapnia</b><br><i>Retention of CO2 in arterial blood (PaCO2 > 45 mm Hg)</i>"]
    C --> D["<b>Carbonic Acid Equilibrium Shift</b><br><i>CO2 + H2O ⇌ H2CO3 ⇌ H+ + HCO3-</i>"]
    D --> E["<b>Increased H+ Concentration</b><br><i>Blood pH falls below 7.35 (Acidemia)</i>"]

    E --> F{"<b>Duration of Hypercapnia</b>"}

    F -->|Acute Phase<br>Minutes to Hours| G["<b>Uncompensated / Acute Respiratory Acidosis</b><br><i>Minimal renal response.<br>Intracellular buffering by Hb & proteins slightly raises plasma HCO3-<br>(Rises ~1 mmol/L for every 10 mm Hg rise in PaCO2)</i>"]
    G --> H["<b>Clinical Consequences (Acute)</b><br>• Cerebral vasodilation causing raised intracranial pressure (ICP)<br>• Morning headaches, papilledema<br>• Anxiety, confusion, psychosis, hallucinations<br>• Tremors, myoclonic jerks, asterixis<br>• Severe cases: CO2 narcosis, coma, and respiratory arrest<br>• Systemic: Peripheral vasodilation, tachycardia, arrhythmias, depressed myocardial contractility"]

    F -->|Chronic Phase<br>Days to Weeks| I["<b>Compensated / Chronic Respiratory Acidosis</b><br><i>Renal compensation maximally activates over 3 to 5 days</i>"]
    I --> J["<b>Renal Compensatory Mechanisms</b><br>• Increased secretion of H+ into tubular lumen<br>• Increased excretion of H+ as ammonium (NH4+) and titratable acids (H2PO4-)<br>• Enhanced reabsorption & generation of new HCO3-<br><i>(HCO3- rises ~3.5 to 4 mmol/L for every 10 mm Hg rise in PaCO2)</i>"]
    J --> K["<b>Clinical Consequences (Chronic)</b><br>• Blood pH returns toward normal (Compensated state)<br>• Characterized by high PaCO2 paired with high plasma HCO3-<br>• Central chemoreceptors adapt and become desensitized to elevated CO2"]
    K --> L["<b>Hypoxic Drive Dependence</b><br><i>Ventilation becomes primarily driven by hypoxia sensed via peripheral chemoreceptors.<br><b>Warning:</b> Administering high-concentration oxygen can suppress this drive,<br>causing profound hypoventilation, worsening hypercapnia, and fatal acidosis.</i>"]

    classDef default fill:#f9f9f9,stroke:#333,stroke-width:2px,color:#000;
    classDef acute fill:#ffe6e6,stroke:#d9534f,stroke-width:2px;
    classDef chronic fill:#e6f2ff,stroke:#0275d8,stroke-width:2px;
    classDef warning fill:#fff3cd,stroke:#f0ad4e,stroke-width:2px;

    class G,H acute;
    class I,J,K chronic;
    class L warning;
```
### Etiology
The root cause of respiratory acidosis is always hypoventilation or a mismatch in ventilation-perfusion that impairs $CO_2$ clearance. 

**Mnemonic to remember the causes of Respiratory Acidosis:** 
Think of a lung trying to breathe but getting a **"CRAMP"**!
*   **C** - **CNS Depression:** Drugs that suppress the medullary respiratory center (e.g., opioids, [[barbiturates]], anesthetic agents).
*   **R** - **Respiratory Muscle Paralysis:** Neuromuscular disorders leading to weakness of the diaphragm and intercostal muscles (e.g., [[poliomyelitis]], [[Guillain-Barré Syndrome - Acute Inflammatory Demyelinating Polyneuropathy|Guillain-Barré Syndrome]], [[myasthenia gravis]]).
*   **A** - **Airway Obstruction:** Conditions blocking gas exchange (e.g., chronic obstructive pulmonary disease, severe [[asthma]], obstructive sleep apnea).
*   **M** - **Mechanical/Chest Wall Defects:** Trauma or structural issues restricting chest expansion (e.g., flail chest, severe kyphoscoliosis).
*   **P** - **Pulmonary Parenchymal Disease:** Conditions impairing gas diffusion (e.g., severe [[Hemodynamic Pulmonary Edema|pulmonary edema]], advanced interstitial fibrosis).

### Compensatory Mechanisms
The body defends against the increase in $H^+$ through a biphasic response: an immediate intracellular buffering mechanism and a delayed, but more powerful, renal mechanism.

| Phase | Timeframe | Mechanism | Expected ABG Change |
| :--- | :--- | :--- | :--- |
| **Acute Compensation** | Minutes to hours | Driven by intracellular fluid buffers (ICF buffers) and red blood cell hemoglobin. Kidneys have not yet adjusted. | For every **10 mm Hg** increase in $PaCO_2$, plasma $[HCO_3^-]$ increases by **1 mEq/L**. |
| **Chronic Compensation** | 3 to 5 days | Kidneys increase renal net acid excretion (RNAE). They increase $H^+$ secretion and massively increase the generation and reabsorption of new bicarbonate ($HCO_3^-$). | For every **10 mm Hg** increase in $PaCO_2$, plasma $[HCO_3^-]$ increases by **3 to 4 mEq/L**. |

### Clinical Manifestations
Because $CO_2$ is highly lipid-soluble, it readily crosses the Blood-Brain Barrier, leading to significant neurological effects.
*   **Neurological:** Decreased central nervous system excitability. Presents as headache, blurred vision, restlessness, confusion, and lethargy.
*   **Severe Cases:** Extreme hypercapnia acts as a central nervous system depressant, leading to CO2 narcosis, tremors, seizures, and eventually coma.
*   **Cardiovascular:** Tachycardia, vasodilation, and potentially life-threatening [[cardiac arrhythmias]] due to the associated acidemia altering cellular membrane potentials.

### Diagnostic Profile (Arterial Blood Gas)
The diagnosis relies on specific findings on an [[Etiology and management of respiratory acidosis|arterial blood gas]] (ABG) panel. 

| Parameter | Uncompensated (Acute) | Compensated (Chronic) |
| :--- | :--- | :--- |
| **pH** | Markedly decreased ($\downarrow$) | Slightly decreased ($\downarrow$) or low-normal |
| **$PaCO_2$** | Markedly increased ($\uparrow$) | Markedly increased ($\uparrow$) |
| **$HCO_3^-$** | Normal or slightly increased ($\uparrow$) | Markedly increased ($\uparrow$) |

*Note: In chronic respiratory acidosis, the significant elevation of bicarbonate serves as the body's primary defense mechanism to return the pH as close to normal (7.4) as possible.*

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
