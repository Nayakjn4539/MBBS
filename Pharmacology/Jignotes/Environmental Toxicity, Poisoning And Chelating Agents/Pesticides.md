---
status: pending
tags: []
subject: Pharmacology
topic: Environmental Toxicity, Poisoning And Chelating Agents
up: 1369
---

# Pesticides

### Pesticides: Toxicity and Management

Pesticides are chemical or biological compounds designed to inhibit the growth of or kill pests (insects, rodents, fungi, weeds). Human exposure commonly occurs as an occupational hazard, via food adulteration, or through environmental pollution. Toxicologically, pesticides pose a severe threat due to their widespread use and potential to cause acute, life-threatening poisonings or chronic environmental toxicity. 

#### Classification of Pesticides
Pesticides are broadly classified into four major categories based on their chemical structure and target mechanisms:

| Pesticide Class | Common Examples | Primary Target / Mechanism |
| :--- | :--- | :--- |
| **Organophosphates (OPs)** | [[Medical Entomology Insecticides and Control Measures\|Malathion]], Parathion, Echothiophate | Irreversible inhibition of acetylcholinesterase |
| **Carbamates** | Carbaryl, Physostigmine, Neostigmine | Reversible inhibition of acetylcholinesterase |
| **Organochlorines** | DDT, [[Lindane]], Aldrin | Interference with neuronal [[Ion channels and pores\|sodium channels]], causing CNS excitation |
| **Pyrethroids** | [[Permethrin]] | Delayed repolarization in insects; very low toxicity in humans |

---

### [[Organophosphate Poisoning]] and Carbamate Poisoning
Organophosphates and carbamates are the most common causes of acute agricultural pesticide poisoning. They primarily affect the [[autonomic nervous system]] and [[central nervous system]] (CNS) by altering neurotransmitter breakdown.

#### Mechanism of Toxicity
Both classes inhibit acetylcholinesterase (AChE), the enzyme responsible for the degradation of the neurotransmitter [[acetylcholine]] (ACh) at the synaptic cleft. 
*   **Organophosphates** bind to the enzyme covalently. Over time, the bond strengthens through a process called "aging," making the inhibition *irreversible*.
*   **Carbamates** bind to the enzyme reversibly, and the inhibition spontaneously resolves over a shorter duration without the aging process.

This inhibition leads to massive accumulation of acetylcholine, causing continuous overstimulation of both **[[muscarinic receptors]]** and **[[nicotinic receptors]]**.

#### Clinical Manifestations
The clinical features can be divided into muscarinic, nicotinic, and central effects. 

**1. Muscarinic Symptoms (Cholinergic Crisis):**
*Mnemonic to remember muscarinic toxicity:* **DUMBBELS**
*   **D** – **[[Acute Diarrhoeal Diseases|Diarrhea]]**
*   **U** – **Urination** (loss of sphincter control)
*   **M** – **Miosis** (pinpoint pupils)
*   **B** – **Bronchorrhea** (excessive respiratory secretions) / **[[Bradycardia]]**
*   **B** – **Bronchospasm**
*   **E** – **Emesis** (vomiting)
*   **L** – **Lacrimation** (tearing)
*   **S** – **Salivation** and **Sweating**

**2. Nicotinic Symptoms:**
*   Muscle fasciculations (involuntary muscle quivering or twitching)
*   Muscle cramps and profound muscle weakness
*   [[Paralysis]] (can involve respiratory muscles leading to respiratory failure)
*   [[Tachycardia]] and [[Systemic hypertension|hypertension]] (due to sympathetic ganglia stimulation, counteracting muscarinic bradycardia)

**3. Central Nervous System (CNS) Symptoms:**
*   Anxiety, restlessness, and confusion
*   [[Seizures]]
*   [[Coma]] and central respiratory depression

#### Management and Antidotal Therapies
Management requires rapid intervention, starting with basic life support (ABC: Airway, Breathing, Circulation) and aggressive decontamination (removal of contaminated clothing, washing skin with soap and water).

*   **Atropine sulfate:** The primary antidote. It is a competitive muscarinic receptor antagonist that rapidly crosses the Blood-Brain Barrier.
    *   *Action:* Reverses the deadly muscarinic effects (bronchorrhea, bronchospasm, bradycardia, DUMBBELS).
    *   *Limitation:* It has *no effect* on nicotinic receptors, meaning it cannot reverse muscle fasciculations or paralysis.
    *   *Dosing Endpoint:* Given intravenously until "atropinization" is achieved (clearing of respiratory secretions, resolution of bradycardia, and pupillary dilation).

*   **Pralidoxime (2-PAM):** A cholinesterase reactivator.
    *   *Action:* Cleaves the phosphate-enzyme bond, restoring active acetylcholinesterase. 
    *   *Target:* Reverses both muscarinic and nicotinic symptoms (especially useful for muscle weakness/fasciculations).
    *   *Crucial Timing:* Must be administered *early* in OP poisoning before the enzyme undergoes irreversible "aging".
    *   *Contraindication:* **Ineffective and potentially hazardous in carbamate poisoning** (e.g., Carbaryl), as carbamates spontaneously detach from the enzyme and do not undergo aging.

> [!warning] Diagram Alert
> Flowchart detailing the stepwise emergency management of organophosphate versus carbamate poisoning, highlighting the use of Atropine and Pralidoxime based on the specific pesticide class

---

### Organochlorine Poisoning
Organochlorines (like DDT and Lindane) were historically used in agriculture and disease vector control but are now largely banned due to severe environmental persistence and bioaccumulation. 

#### Mechanism and Toxicity
*   **Mechanism:** Organochlorines delay the closing of neuronal voltage-gated sodium channels, preventing repolarization and leading to repetitive neuronal discharges.
*   **Clinical Features:** Primarily manifests as severe CNS overstimulation. Symptoms include tremors, hyperreflexia, delirium, and generalized convulsions or seizures. 
*   **Toxicokinetics:** Highly lipid-soluble. They accumulate in adipose tissue and can persist in the human body and the environment for decades. 

#### Management
*   There is no specific antidote for organochlorine poisoning.
*   Treatment is strictly symptomatic and supportive.
*   [[Anticonvulsants|Diazepam]] or phenobarbital is administered intravenously to control seizures and CNS excitation. 
*   Gastric lavage and activated charcoal may be used for recent ingestions. 

---

### Pyrethroids and Botanicals
*   **Permethrin** and other pyrethroids are synthetic derivatives of natural pyrethrins (from chrysanthemum flowers). 
*   **Toxicity:** Extremely low toxicity in humans compared to other pesticides because mammals metabolize them rapidly. They are widely used topically for parasitic skin infections like [[scabies]] and [[pediculosis]] (lice).
*   **Adverse Effects:** Systemic absorption is minimal. May cause transient local skin irritation, tingling, or burning.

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
