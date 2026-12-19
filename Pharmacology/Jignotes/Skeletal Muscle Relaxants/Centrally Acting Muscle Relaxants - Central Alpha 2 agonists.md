---
status: pending
tags: []
subject: Pharmacology
topic: Skeletal Muscle Relaxants
up: 361
---

# Centrally Acting Muscle Relaxants - Central Alpha 2 agonists

# Centrally Acting Muscle Relaxants: Central Alpha-2 Agonists

### Overview of the Class
[[Centrally acting muscle relaxants]] are drugs that reduce skeletal muscle tone and alleviate muscle spasms by acting selectively on the [[central nervous system]] (CNS) rather than directly on the neuromuscular junction or the muscle fiber itself. Within this broad category, **Central Alpha-2 Agonists** form a highly effective sub-class primarily used for neurogenic spasticity. 

The most clinically relevant drug in this class used as a muscle relaxant is **Tizanidine**. Other related drugs include **Clonidine** and **[[Dexmedetomidine]]** (which share the same mechanism but have different primary clinical applications).

---

### Mechanism of Action
Central alpha-2 agonists exert their spasmolytic effects by acting on the higher centers of the spinal cord and brainstem.

*   **Receptor Activation:** They act as agonists at alpha-2 adrenergic receptors ($\alpha_2$ receptors) located in the central nervous system.
*   **Presynaptic Inhibition:** Activation of these receptors leads to increased [[Presynaptic Inhibition and Facilitation#Presynaptic Inhibition|presynaptic inhibition]] of motor neurons.
*   **Neurotransmitter Reduction:** This effectively reduces the influx of [[calcium]] ($Ca^{2+}$) and subsequent release of excitatory neurotransmitters (such as glutamate) from the presynaptic nerve terminals.
*   **Result:** Depression of polysynaptic reflexes and reduction of muscle spasticity and muscle rigidity without causing a profound loss of voluntary muscle strength.

> [!warning] Diagram Alert
> Flowchart illustrating the mechanism of action of Tizanidine: Alpha-2 receptor activation -> increased presynaptic inhibition -> decreased calcium influx -> decreased excitatory neurotransmitter release -> reduction of spinal polysynaptic reflexes -> skeletal muscle relaxation.

---

### Prototype Drug: Tizanidine
Tizanidine is a congener of Clonidine but is specifically utilized for its spasmolytic properties. 

#### Therapeutic Uses
*   **Spasticity** secondary to [[multiple sclerosis]] (MS).
*   **Muscle spasms** related to spinal cord injury.
*   Spasticity following a [[Stroke and Rheumatic Heart Disease|stroke]] or associated with [[cerebral palsy]] and [[amyotrophic lateral sclerosis]] (ALS).

#### Advantages over Clonidine
While Clonidine is also a central $\alpha_2$ agonist capable of treating spasticity, Tizanidine is heavily preferred for muscle relaxation. 
*   **Reason:** Tizanidine has a significantly lesser effect on lowering [[blood pressure]] at the concentrations required to effectively relieve muscle spasm. Clonidine causes pronounced [[Postural Hypotension|hypotension]] at spasmolytic doses.

#### Pharmacokinetics & Dosing
*   **Absorption/Half-life:** Has a very short half-life ($t_{1/2}$).
*   **Dosing:** Initiated at a low dose (2 to 4 mg at bedtime) and titrated upward gradually. Usually given as 2 mg every 6 hours for up to three doses daily. The maximum daily dose is 36 mg.
*   **Metabolism:** Extensively metabolized in the liver primarily by the [[cytochrome P450]] enzyme **CYP1A2**.

#### Adverse Effects
Despite its improved cardiovascular safety profile compared to clonidine, it still possesses typical $\alpha_2$ agonist side effects:
*   **[[Sedation]] and Drowsiness** (Very common; often limits the dose that can be administered during the daytime).
*   **Asthenia** (Generalized weakness).
*   **Dizziness** and **Dry mouth**.
*   **Hypotension** and **[[Bradycardia]]** (Due to decreased central sympathetic outflow, though less severe than clonidine).

#### Withdrawal Precautions
Tizanidine must **never** be discontinued abruptly.
*   **Tapering:** The drug must be withdrawn slowly, tapering by 2 to 4 mg daily.
*   **Rebound Effects:** Abrupt withdrawal can precipitate a severe rebound syndrome characterized by **rebound spasms**, **[[tachycardia]]**, and **rebound hypertension**.

#### Important Drug Interactions
*   **CYP1A2 Inhibitors:** Co-administration with strong CYP1A2 inhibitors (such as [[fluvoxamine]], [[ciprofloxacin]], and [[cimetidine]]) can substantially elevate the area under the curve (AUC) of Tizanidine, leading to severe [[Folate#Toxicity|toxicity]] and profound hypotension.
*   **CNS Depressants:** Additive sedative effects when combined with [[Alcohol - Acute and Chronic|ethanol]] (alcohol), [[benzodiazepines]], and other [[hypnotics]].
*   **Cardiovascular Drugs:** Must be used with extreme caution alongside antiarrhythmics and hypotensive agents due to the risk of additive bradycardia and hypotension.

---

### Mnemonic for Tizanidine
To remember the key pharmacological points of Tizanidine, use the mnemonic **TIZANIDINE**:

*   **T** - **T**aper slowly (Avoid abrupt withdrawal)
*   **I** - **I**ncreases presynaptic inhibition
*   **Z** - **Z**zz (Significant sedation/drowsiness)
*   **A** - **A**lpha-2 adrenergic agonist
*   **N** - **N**ot as hypotensive as Clonidine
*   **I** - **I**ndicated for Multiple Sclerosis & Spinal cord injury
*   **D** - **D**ry mouth (common side effect)
*   **I** - **I**nteracts with CYP1A2 inhibitors (e.g., Ciprofloxacin, Fluvoxamine)
*   **N** - **N**o alcohol (additive CNS depression)
*   **E** - **E**xtreme weakness (Asthenia)

---

### Comparison Table: Alpha-2 Agonists 

| Drug | Primary Indication | Relative Spasmolytic Activity | Relative Hypotensive Effect | Notes |
| :--- | :--- | :--- | :--- | :--- |
| **Tizanidine** | Spasticity | High | Low | Drug of choice in this class for muscle spasms. Metabolized by CYP1A2. |
| **Clonidine** | [[Cardiovascular Diseases\|Hypertension]], Opioid withdrawal | Moderate | High | Use as a muscle relaxant is limited by pronounced hypotension. |
| **Dexmedetomidine** | ICU Sedation, Procedural [[analgesia]] | Moderate | Moderate to High | Given via IV infusion for critically ill/ventilated patients; blunts sympathetic stress response. |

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
