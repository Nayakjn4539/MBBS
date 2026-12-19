---
status: pending
tags: []
subject: Pharmacology
topic: Skeletal Muscle Relaxants
up: 353
---

# Neuromuscular Blocking Agents - Short Acting Depolarizing Blockers

# Neuromuscular Blocking Agents: Short-Acting Depolarizing Blockers

## Overview
Depolarizing Blockers act as agonists at the [[nicotinic receptors]] (Nm) located at the Neuromuscular Junction (NMJ) of skeletal muscles. Currently, **Succinylcholine** (also known as **Suxamethonium**) is the *only* depolarizing muscle relaxant used in clinical practice. 

## Mechanism of Action
Succinylcholine possesses a chemical structure that physically resembles two molecules of [[Acetylcholine]] (ACh) linked together. It binds to and activates the nicotinic receptors (Nm), leading to depolarization of the motor end plate. The blockade occurs in two distinct and sequential phases:

*   **Phase I Block (Depolarizing Phase)**: 
    *   Unlike Acetylcholine, which is rapidly degraded by true acetylcholinesterase at the synapse, Succinylcholine resists immediate degradation and remains at the receptor site for a longer duration.
    *   This causes constant, prolonged depolarization of the muscle membrane.
    *   Clinically, this presents initially as brief, visible muscle twitches called **fasciculations** (often seen over the chest and abdomen).
    *   Because the membrane remains depolarized and cannot reset (refractory state), the fasciculations are quickly followed by **flaccid paralysis**.
    *   *Important Note*: This phase is **not** reversed by anticholinesterase agents (like Neostigmine); in fact, administering them may worsen the paralysis.
*   **Phase II Block (Desensitizing Phase)**:
    *   With prolonged continuous infusion, high doses, or impaired metabolism, the initial depolarization eventually fades, and the membrane gradually repolarizes.
    *   However, the receptor becomes desensitized to Acetylcholine, resulting in a blockade that behaves similarly to a non-depolarizing block.
    *   Phase II block can be partially reversed by anticholinesterase agents.

> [!warning] Diagram Alert
> Flowchart illustrating Phase I and Phase II block progression at the motor end plate

## Pharmacokinetics
*   **Onset of Action**: Extremely rapid (approximately 1 to 1.5 minutes), making it ideal for emergency situations where swift airway control is needed.
*   **Duration of Action**: Ultra-short acting (approximately 5 to 8 minutes).
*   **Metabolism**: It is rapidly hydrolyzed in the blood plasma by **pseudocholinesterase** (also known as plasma cholinesterase or butyrylcholinesterase). It is *not* broken down by true acetylcholinesterase at the NMJ.

## Clinical Uses
Despite its adverse effect profile, the extremely rapid onset and ultra-short duration of Succinylcholine make it highly valuable for specific, short-term clinical procedures:
1.  **[[Endotracheal Intubation]]**: It provides excellent intubating conditions (relaxed jaw, immobile vocal cords, motionless diaphragm) very rapidly, making it the drug of choice for Rapid Sequence Intubation (RSI).
2.  **Electroconvulsive Therapy (ECT)**: Used to prevent severe muscle contractions, convulsions, and associated bone trauma during therapeutic seizure induction.
3.  **Short Surgical Procedures**: Employed for very brief procedures such as diagnostic endoscopies and short orthopedic manipulations.

## Adverse Effects and Toxicity
*Mnemonic to easily remember the side effects of Succinylcholine:* **M**y **H**eart **P**ounds **H**ard **A**fter **S**uccinylcholine

*   **M - Myalgia**: Postoperative muscle soreness and pain are very common due to the initial unsynchronized muscle fasciculations.
*   **H - [[Hyperkalemia]]**: Depolarization forces intracellular potassium (K+) out of the muscle cells into the blood. A standard intubating dose can raise serum K+ by 0.5 mEq/L. This can lead to life-threatening [[cardiac arrhythmias]] or cardiac arrest in susceptible patients.
*   **P - Prolonged Apnea**: In patients with a genetic **Pseudocholinesterase Deficiency** or an atypical variant of the enzyme, the metabolism of the drug is severely delayed, leading to extended respiratory paralysis that requires prolonged mechanical ventilation.
*   **H - [[Malignant Hyperthermia]]**: A rare but potentially fatal genetic hypermetabolic reaction (associated with a mutated Ryanodine receptor, RyR1) involving massive calcium release from the [[Release of Calcium Ions by Sarcoplasmic Reticulum|sarcoplasmic reticulum]]. It is triggered by Succinylcholine, especially when combined with halogenated inhalational anesthetics (like [[Halothane]]). Treatment relies on rapid cooling and IV **Dantrolene**.
*   **A - Autonomic Effects & [[Common pre-operarive problems and management#Arrhythmias|Arrhythmias]]**: It can stimulate parasympathetic ganglia (causing [[bradycardia]], particularly in children or after a second dose) and sympathetic ganglia (causing [[tachycardia]] and [[Systemic hypertension|hypertension]]).
*   **S - Spikes in Pressures**: Causes transient increases in **Intraocular pressure** (due to contraction of extraocular muscles) and **Intragastric pressure** (increasing the risk of regurgitation and [[aspiration pneumonia]]). It also causes a mild increase in intracranial pressure.

## Contraindications
To avoid severe or fatal complications, Succinylcholine is strictly contraindicated in:
*   Patients with extensive **[[burns]]**, severe **crush injuries**, or massive soft tissue trauma (extremely high risk of lethal Hyperkalemia).
*   Neurological diseases like **paraplegia**, **spinal cord injury**, or **[[muscular dystrophy]]** (up-regulation of extra-junctional receptors causes massive K+ release upon depolarization).
*   Patients with a personal or family history of **Malignant Hyperthermia**.
*   Patients with known **Pseudocholinesterase Deficiency**.
*   Patients with open eye injuries or narrow-angle [[glaucoma]] (due to increased intraocular pressure).

## Important Drug Interactions
| Co-administered Drug | Effect on Succinylcholine |
| :--- | :--- |
| **Inhalational Anesthetics** (e.g., Halothane, [[Isoflurane]]) | Potentiate neuromuscular block; significantly increase the risk of triggering Malignant Hyperthermia. |
| **Anticholinesterase Agents** (e.g., Neostigmine) | Inhibit pseudocholinesterase, which delays the breakdown of Succinylcholine and prolongs the Phase I block. |
| **[[Calcium Channel Blockers]]** | Enhance neuromuscular blockade. |
| **Aminoglycoside Antibiotics** | Synergistically potentiate the neuromuscular block. |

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
