---
status: pending
tags: []
subject: Pharmacology
topic: Cholinergic Drugs
up: 75
---
# Acute Anticholinesterase Poisoning - Organophosphates and carbamates

### Acute Anticholinesterase Poisoning

Acute anticholinesterase poisoning primarily occurs due to exposure to organophosphates (e.g., malathion, parathion) or carbamates (e.g., carbaryl), which are widely used as [[pesticides]] and [[insecticides]]. These agents inhibit the acetylcholinesterase enzyme, leading to a massive accumulation of [[acetylcholine]] at synapses and neuromuscular junctions. 

#### Pathophysiology
*   **Organophosphates:** Bind to the esteratic site of the acetylcholinesterase enzyme and cause **irreversible inhibition**. Over time, the enzyme-toxin complex undergoes "aging", making the inhibition permanent.
*   **Carbamates:** Cause **reversible inhibition** of the acetylcholinesterase enzyme.

---

#### Clinical Features (Toxidrome)
The accumulation of acetylcholine leads to continuous overstimulation of [[muscarinic receptors]] and [[nicotinic receptors]], as well as central nervous system disturbances. 

**1. Muscarinic Effects**
These effects result from parasympathetic overstimulation and affect smooth muscles and exocrine glands. 

> **Mnemonic for Muscarinic Effects:** 
> Remember **DUMBBELS** to easily recall the profound secretory and smooth muscle actions!
> *   **D** - [[Acute Diarrhoeal Diseases|Diarrhea]] / Defecation (involuntary)
> *   **U** - Urination (involuntary)
> *   **M** - Miosis (Pinpoint pupils)
> *   **B** - Bronchorrhea (excessive respiratory secretions)
> *   **B** - [[Bradycardia]] / Bronchospasm
> *   **E** - Emesis (nausea and vomiting)
> *   **L** - Lacrimation (tearing)
> *   **S** - Salivation / Sweating (excessive)

**2. Nicotinic Effects**
These effects occur at the neuromuscular junction and autonomic ganglia.
*   Muscle fasciculations (involuntary quivering or twitching).
*   Muscle weakness and eventual flaccid paralysis.
*   [[Tachycardia]] and [[Systemic hypertension|hypertension]] (due to ganglionic stimulation).

**3. Central Nervous System (CNS) Effects**
*   Somnolence, confusion, and lethargy.
*   [[Seizures]] and [[coma]].
*   Central respiratory depression.

---

#### Management of Anticholinesterase Poisoning

> [!warning] Diagram Alert
> management algorithm for acute anticholinesterase poisoning

**1. Resuscitation and Decontamination**
*   **Airway, Breathing, Circulation (ABCs):** Ensure a patent airway and provide adequate oxygenation. Respiratory failure is a primary cause of death.
*   **Decontamination:** Remove all contaminated clothing and wash the skin thoroughly with soap and water to halt further absorption. [[Gastric lavage]] may be considered for oral ingestions.

**2. Specific Pharmacological Therapy**

| Drug Category | Target Symptoms | Mechanism of Action | Clinical Notes |
| :--- | :--- | :--- | :--- |
| **[[Atropine]]** | Muscarinic symptoms (DUMBBELS) | Competitive antagonist at muscarinic receptors. | The primary life-saving antidote. It reverses life-threatening bronchorrhea and bronchospasm. It has *no effect* on nicotinic receptors (will not reverse muscle paralysis). |
| **Pralidoxime (2-PAM)** | Nicotinic symptoms (Fasciculations, weakness) | Cholinesterase reactivator belonging to the oximes group. Binds to the anionic site to detach the organophosphate. | Must be given early before enzyme "aging" occurs. Reverses muscle fasciculations and paralysis. **Ineffective in carbamate poisoning**. |

**Important Clinical Pearls:**
*   **Endpoint of Atropinization:** The most reliable clinical endpoint to indicate adequate atropine dosing is the **normalization of respiratory secretions** (clearing of the lungs) and the reversal of miosis to normal pupillary size.
*   **The Organophosphate vs. Carbamate Difference:** While Atropine is used for both types of poisoning, Pralidoxime is **contraindicated** in [[Insecticides#Carbamate Poisoning|carbamate poisoning]]. Oximes are ineffective against carbamates and may actually worsen the toxicity due to their own weak anticholinesterase activity.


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
