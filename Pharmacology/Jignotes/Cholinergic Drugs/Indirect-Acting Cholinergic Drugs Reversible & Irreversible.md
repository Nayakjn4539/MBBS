---
status: pending
tags: []
subject: Pharmacology
topic: Cholinergic Drugs
up: 73
---

# Indirect-Acting Cholinergic Drugs Reversible & Irreversible

# Indirect-Acting Cholinergic Drugs (Anticholinesterases)

### Mechanism of Action
Anticholinesterase agents do not bind directly to cholinergic receptors. Instead, they act indirectly by inhibiting the enzyme acetylcholinesterase (AChE), which is normally responsible for the rapid hydrolysis of the neurotransmitter [[acetylcholine]] (ACh) into choline and acetate at the [[synaptic cleft]]. 

By inhibiting this enzyme, these drugs prevent the breakdown of acetylcholine, causing it to accumulate in the synaptic space. This results in prolonged and enhanced stimulation of both [[muscarinic receptors]] and [[nicotinic receptors]] throughout the [[central nervous system]] and peripheral [[autonomic nervous system]].

> [!warning] Diagram Alert
> Flowchart illustrating the accumulation of acetylcholine at the synaptic cleft following the administration of an anticholinesterase agent, detailing subsequent muscarinic and nicotinic receptor hyperstimulation

---

### Classification of Anticholinesterases
These agents are broadly classified into two main categories based on the nature and duration of their bond with the acetylcholinesterase enzyme:
1.  **Reversible Anticholinesterases**: Form weak or moderately stable bonds (ionic or carbamyl bonds) with the enzyme, lasting minutes to hours.
2.  **Irreversible Anticholinesterases**: Form highly stable, covalent phosphorylated bonds with the enzyme, lasting days to weeks.

---

### 1. Reversible Anticholinesterases

Reversible agents temporarily bind to acetylcholinesterase and are further sub-divided into short-acting (alcohols) and intermediate-acting (carbamates) agents. 

#### Short-Acting Agents
*   **Edrophonium**: A quaternary ammonium compound that binds reversibly to the anionic site of the enzyme via a weak ionic bond. Because the bond is easily broken, its duration of action is extremely brief (5-15 minutes). 
    *   *Clinical Application*: Primarily used as a diagnostic tool for [[myasthenia gravis]] (the "Tensilon test") and to differentiate between a myasthenic crisis and a cholinergic crisis.

#### Intermediate-Acting Agents (Carbamates)
These drugs form a carbamyl bond at the esteratic site of the enzyme, requiring slow hydrolysis to break.

| Drug | Key Features & Pharmacokinetics | Primary Clinical Uses |
| :--- | :--- | :--- |
| **Physostigmine** | Natural tertiary amine; highly lipid-soluble, easily crosses the [[Blood-Brain Barrier\|blood-brain barrier]] to stimulate central receptors. | Antidote for anticholinergic toxicity (e.g., [[atropine poisoning]], belladonna overdose). |
| **Neostigmine** | Synthetic quaternary amine; poorly absorbed, does *not* cross the blood-brain barrier. Stimulates skeletal muscle directly. | Symptomatic treatment of myasthenia gravis; reversal of nondepolarizing neuromuscular blockers after surgery; treats postoperative [[urinary retention]] and ileus. |
| **Pyridostigmine** | Synthetic quaternary amine; longer duration of action than neostigmine (3–6 hours). | Drug of choice for chronic, long-term maintenance therapy in myasthenia gravis. |
| **Donepezil, Rivastigmine, Galantamine** | Tertiary amines; highly lipid-soluble and specifically targeted to the central nervous system. | Treatment of mild to moderate [[Alzheimer's disease]] (improves cognitive function by boosting central ACh levels). |

---

### 2. Irreversible Anticholinesterases (Organophosphates)

Most irreversible inhibitors are synthetic organophosphates. They covalently bind to the serine hydroxyl group at the catalytic (esteratic) site of acetylcholinesterase, phosphorylating the enzyme. 

*   **Mechanism of "Aging"**: Once phosphorylated, the enzyme-drug complex undergoes a process called "aging," which involves the spontaneous loss of an alkyl group. After aging occurs, the enzyme is permanently inactivated, and normal synaptic function can only be restored through the synthesis of new acetylcholinesterase molecules, which can take weeks.
*   **Clinical Agents**: 
    *   **Echothiophate**: Once used topically as eye drops for chronic open-angle glaucoma, though largely obsolete due to systemic toxicity.
*   **Toxic Agents**: Highly potent and volatile organophosphates are used as insecticides (e.g., [[Medical Entomology Insecticides and Control Measures\|Malathion]], Parathion) or chemical warfare nerve agents (e.g., Sarin, Soman, VX).

---

### [[Organophosphate Poisoning]] (Cholinergic Toxicity)

Accidental ingestion or agricultural exposure to organophosphates results in a massive buildup of acetylcholine, triggering a potentially lethal parasympathetic overdrive and neuromuscular blockade.

**Mnemonic for Cholinergic Toxicity: DUMBBELLSS**
*   **D** – [[Acute Diarrhoeal Diseases|Diarrhea]]
*   **U** – Urination (involuntary)
*   **M** – Miosis (pinpoint pupils)
*   **B** – Bronchorrhea (excessive respiratory secretions)
*   **B** – [[Bradycardia]]
*   **E** – Emesis (vomiting)
*   **L** – Lacrimation (tearing)
*   **L** – Lethargy
*   **S** – Salivation
*   **S** – Sweating

*Note: In addition to the muscarinic symptoms above, patients experience nicotinic toxicity including muscle fasciculations, severe weakness, convulsions, and ultimately respiratory failure secondary to diaphragmatic paralysis.*

#### Management of Organophosphate Poisoning
1.  **[[Atropine]]**: A competitive muscarinic antagonist given in massive doses to block the widespread muscarinic effects and clear respiratory secretions. It does *not* reverse the nicotinic skeletal muscle paralysis.
2.  **Pralidoxime (2-PAM)**: A specific cholinesterase reactivator. It binds to the organophosphate molecule and pulls it off the enzyme. **Crucial Rule**: It must be administered *before* the "aging" process completes, otherwise it is entirely ineffective.

---

### Clinical Application: Differentiating Myasthenic Crisis vs. Cholinergic Crisis

Patients with myasthenia gravis treated with carbamates may present with acute, severe muscle weakness and respiratory distress. The physician must determine whether the weakness is due to under-medication (myasthenic crisis) or over-medication (cholinergic crisis causing depolarization block).

*   **The Edrophonium (Tensilon) Test**: A small dose of intravenous edrophonium (2 mg) is administered under close monitoring (with a ventilator and atropine on standby).
    *   **If muscle power improves:** The patient is in a **Myasthenic Crisis** (requires higher doses of their regular anticholinesterase therapy).
    *   **If muscle weakness deteriorates:** The patient is in a **Cholinergic Crisis** (requires immediate cessation of anticholinesterases and supportive care).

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
