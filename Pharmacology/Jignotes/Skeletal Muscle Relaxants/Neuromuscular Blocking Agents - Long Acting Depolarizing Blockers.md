---
status: pending
tags: []
subject: Pharmacology
topic: Skeletal Muscle Relaxants
up: 351
---

# Neuromuscular Blocking Agents - Long Acting Depolarizing Blockers

### Neuromuscular Blocking Agents: Depolarizing Blockers

*Note: In classical pharmacology, depolarizing blockers (such as Succinylcholine) are intrinsically **ultra-short acting**. They only become "long-acting" under specific abnormal physiological circumstances (e.g., genetic enzyme deficiencies) causing a prolonged block. Conversely, true structurally **long-acting neuromuscular blockers** belong entirely to the **nondepolarizing (competitive)** class. Both aspects are comprehensively detailed below.*

#### 1. Depolarizing Neuromuscular Blockers
Succinylcholine (also known as suxamethonium) is the only clinically used depolarizing muscle relaxant. Historically, Decamethonium was also used but is now obsolete.

**Mechanism of Action**
Succinylcholine has a high affinity for nicotinic NM receptors at the neuromuscular junction (NMJ). Because it is structurally composed of two linked [[acetylcholine]] molecules, it acts as a strong receptor agonist.

The action of depolarizing blockers occurs in two distinct phases:
*   **Phase I Block (Depolarizing):** The drug binds to the NM receptors and causes persistent depolarization of the motor end plate. This manifests initially as visible muscle fasciculations (twitches), followed rapidly by a flaccid paralysis. Because the membrane remains depolarized, it is refractory to further impulses. *Crucially, this phase cannot be reversed by anticholinesterases like Neostigmine; administering them will actually worsen the paralysis*.
*   **Phase II Block (Desensitizing):** With continuous infusion, high doses, or impaired drug metabolism, the membrane gradually repolarizes, but the nicotinic NM receptors become desensitized to acetylcholine. At this stage, the block clinically resembles a nondepolarizing block and can be partially reversed by anticholinesterases.

> [!warning] Diagram Alert
> Flowchart comparing the mechanism of Phase I and Phase II neuromuscular block at the motor end plate

**Pharmacokinetics & The "Long-Acting" Phenomenon**
*   **Normal Metabolism:** Succinylcholine is rapidly hydrolyzed in the plasma by pseudocholinesterase (butyrylcholinesterase). Thus, it has a very rapid onset (1-1.5 minutes) and a brief duration of action (5-8 minutes). 
*   **Prolonged Action (Apnea):** Succinylcholine transforms into a dangerous, "long-acting" blocker in patients with a genetic pseudocholinesterase deficiency (atypical pseudocholinesterase) or severe [[Chronic Liver Disease|liver disease]]. In these patients, the drug is not degraded effectively, leading to prolonged respiratory paralysis (apnea) and a rapid shift into a Phase II block.

#### 2. Adverse Effects of Succinylcholine
**Mnemonic:** **High MAGIC**
*   **H**yperkalemia: Rapid release of intracellular [[potassium]] can cause fatal [[hyperkalemia]], particularly dangerous in patients with severe burns, crush injuries, or nerve damage.
*   **M**uscle soreness/myalgia: Postoperative muscle pain is common, caused by the initial muscle fasciculations tearing microfibers. 
*   **A**pnea: Prolonged respiratory arrest in patients with pseudocholinesterase deficiency.
*   **G**astric pressure increase: Increased risk of regurgitation and aspiration, especially in obese patients or those with [[Gastro-oesophageal reflux Disease|gastroesophageal reflux disease]] (GERD). 
*   **I**ntraocular and Intracranial pressure increase: Can be hazardous in patients with [[glaucoma]] or head trauma. 
*   **C**ardiac arrhythmias: Bradycardia can occur due to vagal stimulation, or arrhythmias can trigger secondary to hyperkalemia. 

**Special Complication: [[Malignant Hyperthermia]]**
*   A rare, life-threatening genetic trait characterized by uncontrolled release of calcium from the [[Release of Calcium Ions by Sarcoplasmic Reticulum|sarcoplasmic reticulum]]. 
*   It is triggered by Succinylcholine, especially when combined with halogenated inhalational anesthetics (like [[halothane]]).
*   Presents with severe muscle rigidity, rapid hyperthermia, [[tachycardia]], and [[metabolic acidosis]].
*   **Treatment:** Intravenous Dantrolene (a direct-acting muscle relaxant), rapid cooling, and 100% oxygen.

#### 3. True Long-Acting Nondepolarizing Blockers
If prolonged therapeutic muscle relaxation is required (e.g., for extensive surgeries or mechanical ventilation in the ICU), **nondepolarizing competitive blockers** are used. These agents act as competitive antagonists at the nicotinic NM receptors. 

The primary **long-acting nondepolarizing blockers** include:
1.  **Pancuronium:** A synthetic steroidal compound. It is long-acting (duration 60–120 minutes) and can cause tachycardia and elevated blood pressure due to its vagolytic action. It relies heavily on renal excretion.
2.  **d-Tubocurarine:** The historic prototype, rarely used today. It causes significant histamine release and ganglionic blockade, leading to profound [[Postural Hypotension|hypotension]] and bronchospasm. Duration is 40–60 minutes. 
3.  **Doxacurium:** A bisquaternary compound with the slowest onset and the longest duration of action (60-120 minutes). It provides cardiovascular stability with virtually no histamine release.
4.  **Pipecuronium:** Another long-acting steroidal agent (duration 50-100 minutes) mostly reliant on renal elimination. 

#### 4. Summary Tables

| Feature | Phase I Block (Depolarizing) | Phase II Block (Desensitizing) |
| :--- | :--- | :--- |
| **Pathophysiology** | Persistent depolarization | Membrane repolarizes; receptor desensitized |
| **Initial Fasciculations** | Present | Absent |
| **Response to Tetanic Stimulation** | Sustained (no fade) | Fade present |
| **Effect of Anticholinesterase (e.g., Neostigmine)** | **Worsens block** | **Partially reverses block** |
| **Clinical Presentation** | Expected normal response | Overdose or pseudocholinesterase deficiency |

| Property | Depolarizing Blockers | Nondepolarizing Blockers |
| :--- | :--- | :--- |
| **Prototype Drugs** | Succinylcholine, Decamethonium | d-Tubocurarine, Pancuronium, Vecuronium |
| **Mechanism** | Persistent agonist at NM receptors | Competitive antagonist at NM receptors |
| **Type of Paralysis** | Spastic (fasciculations) → Flaccid | Flaccid (no initial fasciculations) |
| **Reversal Agents** | None (supportive care/time) | Neostigmine, Edrophonium, Sugammadex |
| **Duration Category** | Ultra-short (unless abnormal metabolism) | Short, Intermediate, or Long-acting |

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
