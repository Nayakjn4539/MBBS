---
status: pending
tags: []
subject: Pharmacology
topic: Environmental Toxicity, Poisoning And Chelating Agents
up: 1370
---
# Insecticides

### Classification of Insecticides
Insecticides are chemical agents used to destroy or control pests. They are a major source of occupational and environmental poisoning and are broadly classified into four major groups based on their chemical structure and mechanism of toxicity:
1.  **Organophosphates (OPs)**: e.g., [[Medical Entomology Insecticides and Control Measures\|Malathion]], Parathion, Diazinon.
2.  **Carbamates**: e.g., Carbaryl, Propoxur.
3.  **Organochlorines**: e.g., [[Medical Entomology Insecticides and Control Measures|DDT]] (Dicophane), [[Lindane]] (Gamma benzene hexachloride), Aldrin. 
4.  **Pyrethroids / Botanicals**: e.g., [[Permethrin]], Pyrethrum.

---

### Organophosphate (OP) Poisoning
Organophosphates are highly lipid-soluble agents commonly used in agriculture. OP poisoning is one of the most common toxicological emergencies, often resulting from occupational exposure, accidental ingestion, or suicidal attempts.

#### Mechanism of Toxicity
*   OPs act by phosphorylating and **irreversibly inhibiting** the enzyme acetylcholinesterase (AChE).
*   This leads to a massive accumulation of [[acetylcholine]] (ACh) at muscarinic and nicotinic synapses in the central and peripheral nervous systems. 
*   **Aging**: Over time, the phosphorylated enzyme complex undergoes a structural change ("aging"), making the inhibition permanently irreversible.

#### Clinical Manifestations
The symptoms of OP toxicity can be divided into three categories based on the receptors overstimulated:

**1. Muscarinic Effects:**
*   **DUMBBELS** (Mnemonic to remember cholinergic muscarinic toxicity):
    *   **D**iarrhea / Diaphoresis 
    *   **U**rination
    *   **M**iosis (pin-point pupil)
    *   **B**ronchorrhea (excessive respiratory secretions) / **B**radycardia
    *   **E**mesis (nausea/vomiting)
    *   **L**acrimation
    *   **S**alivation / Sweating

**2. Nicotinic Effects:**
*   Skeletal muscle fasciculations (involuntary quivering/twitching).
*   Muscle weakness, cramps, and eventually flaccid paralysis (can affect respiratory muscles).
*   Tachycardia and hypertension (due to sympathetic ganglion stimulation).

**3. Central Nervous System (CNS) Effects:**
*   Anxiety, restlessness, confusion, ataxia.
*   Depression of the respiratory and cardiovascular centers.
*   [[Seizures]] and [[coma]] in severe cases.

> [!warning] Diagram Alert
> Flowchart illustrating the mechanism of acetylcholinesterase inhibition by organophosphates, leading to accumulation of acetylcholine and subsequent muscarinic, nicotinic, and CNS manifestations

#### Management of OP Poisoning
1.  **Decontamination**: Remove contaminated clothing immediately and wash skin vigorously with soap and water (OPs are readily absorbed through the skin). If ingested, perform [[gastric lavage]] if the patient presents early.
2.  **Airway and Respiration**: Maintain airway patency and administer oxygen. Suctioning of excessive secretions (bronchorrhea) is crucial.
3.  **Specific Antidotes**:
    *   **[[Atropine]]**: An anticholinergic drug that competitively blocks muscarinic receptors. It is the drug of choice to control muscarinic symptoms (bronchorrhea, bradycardia, salivation) but has **no effect** on nicotinic signs like muscle fasciculations or paralysis. Titrate dose to clinical endpoints (clearance of chest secretions, pupillary dilation, heart rate >80 bpm).
    *   **Pralidoxime (2-PAM)**: A cholinesterase reactivator. It acts by binding to the organophosphate-AChE complex and detaching the OP, regenerating the active enzyme. It effectively treats the **nicotinic symptoms** (like muscle fasciculations). *Note: It must be administered before enzyme "aging" occurs.*

---

### Carbamate Poisoning
Carbamates (e.g., Carbaryl, Baygon) are also widely used insecticides with a clinical profile similar to OPs, but with distinct toxicological nuances.

#### Mechanism and Clinical Features
*   Like OPs, they inhibit acetylcholinesterase, leading to an excess of acetylcholine.
*   However, the inhibition is **reversible** (they carbamylate the enzyme, which spontaneously hydrolyzes within hours). Therefore, toxicity is usually self-limiting and shorter in duration compared to OPs.
*   Clinical presentation is nearly identical to OP poisoning, featuring DUMBBELS, miosis (pin-point pupils), and muscle weakness.

#### Management
*   **Atropine** is the mainstay of therapy to control muscarinic hypersecretion and bradycardia.
*   **Contraindication of Oximes**: **Pralidoxime** is generally **contraindicated** or considered hazardous in oral carbamate poisoning, as it may form a more toxic complex and worsen the inhibition. 

---

### Organochlorine Poisoning
Organochlorines are persistent environmental pollutants. Due to severe ecological persistence and toxicity, many (like DDT) have been banned or restricted worldwide, though Lindane is still used as an ectoparasiticide for [[scabies]] and [[pediculosis]].

#### Mechanism of Toxicity
*   Highly lipid-soluble chemicals that accumulate and get stored in body fat and adipose tissue.
*   They act directly as neurotoxins by interfering with nerve cell membrane kinetics—specifically, they alter [[Ion channels and pores|sodium channels]], causing a delay in repolarization and leading to repetitive neuronal discharges.

#### Clinical Manifestations
*   Toxicity primarily affects the CNS, producing generalized hyperexcitability.
*   Early signs: Nausea, vomiting, apprehension, paresthesias, and hyperreflexia.
*   Severe signs: Muscle tremors, severe weakness, and generalized convulsions.
*   Chronic exposure leads to hepatic enzyme induction (microsomal enzyme inducer).

#### Management
*   There is no specific antidote for organochlorine toxicity.
*   Treatment is entirely symptomatic and supportive.
*   [[Anticonvulsants|Diazepam]] or [[Phenobarbitone]] (sedative-hypnotics/anticonvulsants) are the drugs of choice to control acute seizures and convulsions. 

---

### Pyrethroids
Pyrethroids (e.g., Permethrin) are synthetic analogs of naturally occurring pyrethrins derived from chrysanthemum flowers.

#### Mechanism and Clinical Profile
*   They act by disrupting voltage-gated sodium channels in insect nerves, delaying depolarization and causing neurological paralysis in the insect.
*   **Human Safety**: They possess very low toxicity in humans (40 to 400 times lower than Lindane) because they are poorly absorbed through human skin and rapidly metabolized by mammalian liver esterases.
*   **Therapeutic Use**: The primary medical indication for Permethrin is as a topical treatment of choice for scabies and pediculosis (head/body lice).
*   **Adverse Effects**: Toxicity is rare but can include mild, transient localized reactions such as burning, itching, tingling, erythema, or rash at the application site.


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
