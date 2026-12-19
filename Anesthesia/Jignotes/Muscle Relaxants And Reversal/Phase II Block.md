---
status: pending
tags: []
subject: Anesthesia
topic: Muscle Relaxants And Reversal
up: 124
---

# Phase II Block

# Phase II Neuromuscular Blockade

### Definition and Overview
A **Phase II block**, also known as a **Dual block** or **Desensitization block**, is an abnormal physiological state that occurs following the administration of a depolarizing neuromuscular blocking agent, exclusively **Succinylcholine (Suxamethonium)**. While Succinylcholine typically creates a *Phase I block* (sustained depolarization), prolonged exposure or excessive dosing causes the block's characteristics to change, clinically resembling the profile of a **nondepolarizing** muscle relaxant.

### Etiology and Risk Factors
A Phase II block does not happen under normal, single-intubating-dose conditions. It is triggered by an overwhelming or prolonged presence of Succinylcholine at the Neuromuscular Junction (NMJ):
*   **Excessive Dosage:** Typically occurs when the intravenous dose of Succinylcholine exceeds **3 to 5 mg/kg**, or when the total cumulative dose exceeds **500 mg**.
*   **Prolonged Infusion:** Repeated boluses or continuous infusions of Succinylcholine.
*   **Pseudocholinesterase Deficiency:** Patients with abnormal plasma cholinesterase activity (e.g., atypical pseudocholinesterase genetic variants) fail to metabolize Succinylcholine efficiently, leading to prolonged NMJ exposure and subsequent Phase II block.

### Pathophysiology
The exact cellular mechanisms of a Phase II block remain poorly understood, but the fundamental transition is clear: the postjunctional membrane **repolarizes** but remains utterly **unresponsive (desensitized)** to normal Acetylcholine (ACh). 
Proposed mechanisms for this receptor failure include:
*   **Desensitization:** Repeated or prolonged doses induce structural and conformational changes in the nicotinic acetylcholine receptor, rendering it inactive.
*   **Channel Blockade:** Succinylcholine molecules may physically enter and obstruct the open ion channels, preventing proper ion flux.
*   **Calcium-Mediated Injury:** Intracellular calcium derangements may cause temporary toxic injury to the motor end-plate.
*   **Non-Excitable End-Plates:** The development of non-excitable areas around the repolarized end-plates prevents the spread of action potentials typically initiated by ACh.

***Mnemonic to remember Phase II Block essentials:***
**D-U-A-L**
**D** - **D**esensitized receptors (membrane is repolarized but unresponsive)
**U** - **U**nsustained tetany & TOF (Pathognomonic **Fade** is present)
**A** - **A**bnormal dose (> 3-5 mg/kg) or **A**typical pseudocholinesterase
**L** - **L**eave the patient on the ventilator (Primary treatment is mechanical ventilation)

### Neuromuscular Monitoring and Diagnosis
The diagnosis of a Phase II block is confirmed using a peripheral nerve stimulator. **The presence of "fading" on a monitor in a patient who has only received Succinylcholine is pathognomonic for a Phase II block**.

*   **Train-of-Four (TOF):** Demonstrates **Fade** (TOF ratio strictly < 0.3).
*   **Tetanic Stimulation:** Demonstrates **Fade** (unsustained contraction).
*   **Double-Burst Stimulation (DBS):** Demonstrates **Fade**.
*   **Post-Tetanic Potentiation (PTC):** **Present** (unlike Phase I block, where it is absent).
*   **Fasciculations:** **Absent** (fasciculations only precede a Phase I block).

### Phase I vs. Phase II Block Comparison

| Clinical Feature | Phase I Block (Normal SCh response) | Phase II Block (Dual Block) |
| :--- | :--- | :--- |
| **Pathophysiology** | Sustained Depolarization | Repolarized but Desensitized |
| **Train-of-Four (TOF)** | Decreased equally (Ratio > 0.7, No Fade) | **Fade present** (Ratio < 0.3) |
| **Tetanic Stimulation** | Decreased but sustained (No Fade) | **Fade present** (Unsustained) |
| **Post-Tetanic Potentiation** | Absent | **Present** |
| **Fasciculations** | Present initially | Absent |
| **Effect of Nondepolarizers** | Antagonizes the block | **Augments** the block |
| **Effect of Succinylcholine** | Augments the block | **Augments** the block |
| **Effect of Neostigmine** | Augments the block (Worsens it) | **Antagonizes** the block (Reverses it) |

### Management and Treatment
The management of a Phase II block requires patience and supportive care, as pharmacological interventions can be risky if mistimed.

1.  **Mechanical Ventilation (Primary Treatment):** The absolute safest and most critical intervention is to **maintain Intermittent Positive Pressure Ventilation (IPPV)** and provide supportive care while waiting for spontaneous recovery. Approximately 50% of individuals will spontaneously reverse the block within 10 to 15 minutes.
2.  **Pharmacological Reversal (Use with Extreme Caution):** 
    *   Anticholinesterases like **Neostigmine** *can* antagonize a Phase II block, but they must be used strictly under specific conditions.
    *   *Prerequisites for Neostigmine:* There must be definitive fade on the TOF monitor, and **sufficient time must have passed (at least 30 minutes) for the circulating concentration of Succinylcholine to be negligible**. 
    *   *The Danger:* If Neostigmine is administered too early while Succinylcholine is still in the blood, it will inhibit pseudocholinesterase. This prevents the breakdown of the remaining Succinylcholine, dramatically worsening and prolonging the paralysis.
3.  **Treatment of Underlying Genetic Variants:** If the Phase II block is caused by a homozygous atypical pseudocholinesterase variant (where spontaneous recovery could take 6-8 hours), the administration of **Fresh Frozen Plasma (FFP)** or synthetic cholinesterase preparations may be indicated to supply the missing enzyme and clear the drug.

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
