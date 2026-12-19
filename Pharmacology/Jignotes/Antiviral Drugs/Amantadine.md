---
status: pending
tags: []
subject: Pharmacology
topic: Antiviral Drugs
up: 1096
---

# Amantadine

### **Overview of Amantadine**
Amantadine is a unique tricyclic amine and adamantane derivative primarily developed as an antiviral drug but serendipitously discovered to possess significant antiparkinsonian properties. It is clinically evaluated for its dual utility in managing respiratory virus infections and neurodegenerative movement disorders. 

> [!warning] Diagram Alert
> Flowchart illustrating the dual mechanisms of action of Amantadine showing its interaction with the viral M2 proton channel on one side and its central neurotransmitter modulation including dopamine release and NMDA antagonism on the other side

---

### **Mechanism of Action**

The mechanism of Amantadine is distinctly divided based on its therapeutic target:

#### **1. Antiviral Action**
* **Target:** Acts specifically on the M2 protein of influenza A viruses.
* **Process:** The M2 protein acts as a vital proton channel spanning the [[HIV infection of T cell#Viral Envelope|viral envelope]], which is required for the uncoating of viral particles within the host cell. By binding to this channel, Amantadine inhibits the viral uncoating process, blocking an early step in viral replication.
* **Limitation:** It is strictly active against influenza A, exhibiting no efficacy against influenza B. 

#### **2. Antiparkinsonian Action**
Amantadine exerts multifactorial effects on central neurotransmitters implicated in [[Parkinson's disease]]:
* **Dopaminergic System:** Increases the presynaptic synthesis and release of [[Dopamine Precursor - Levodopa|dopamine]].
* **Glutamatergic System:** Acts as an antagonist by inhibiting the N-methyl-d-aspartate (NMDA) receptors. 
* **Cholinergic System:** Exhibits weak blockade of cholinergic receptors (anticholinergic effects).

---

### **Pharmacokinetics**
* **Absorption:** Administered orally.
* **Metabolism & Excretion:** It is largely unmetabolized and gets excreted unchanged in the urine over a period of 2 to 3 days. 
* **Duration of Action:** The effect of a single therapeutic dose lasts approximately 8 to 12 hours.

---

### **Clinical Indications & Dosage**

| Therapeutic Indication | Clinical Context & Usage | Standard Dosage |
| :--- | :--- | :--- |
| **Influenza A Infection** | Used for both prophylaxis and treatment. Must be initiated within 2 days of infection. *Note: Seldom used currently due to widespread global resistance*. | **Treatment:** 200 mg/day for 5 days. <br>**Prophylaxis:** 100 mg/day to 200 mg/day (single or divided doses). |
| **Parkinson's Disease** | Used in milder cases or in short courses as an adjunct to [[Dopamine Precursor - Levodopa\|levodopa]] in advanced disease to suppress motor fluctuations and dyskinesia. Less efficacious than levodopa, and tolerance develops readily. | **Standard Dose:** 100 mg BD (twice daily). |

---

### **Adverse Effects**

Though generally associated with fewer adverse effects than levodopa, Amantadine can produce a range of dose-related and idiosyncratic toxicities:

* **Central Nervous System (CNS):** 
  * Restlessness, agitation, nervousness, and confusion.
  * Insomnia, nightmares, and concentration difficulties.
  * **Acute toxic psychosis** and hallucinations (can be induced at high doses).
* **Gastrointestinal (GI):** 
  * Nausea, loss of appetite (anorexia), and epigastric discomfort.
* **Autonomic/Anticholinergic:** 
  * Orthostatic hypotension, dry mouth, and [[urinary retention]].
* **Dermatological & Vascular:** 
  * **[[Livedo reticularis]]:** A characteristic, bluish, mottled skin discoloration combined with peripheral edema (ankles). This is attributed to the local release of catecholamines resulting in postcapillary vasoconstriction.
* **Teratogenicity:** 
  * **Contraindicated** in pregnancy due to documented teratogenic effects.

---

### **Viral Resistance**

* **Mechanism:** Viral resistance develops very rapidly (within 2 to 3 days of initiating therapy) due to a single mutation in the RNA sequence encoding the transmembrane domain of the M2 protein.
* **Clinical Impact:** All H3N3 strains, as well as widespread H5N1 strains (avian flu) and H1N1 strains (swine flu) of influenza A, are now highly resistant worldwide. Consequently, adamantanes have largely been replaced by newer, broad-spectrum antiviral agents like [[Oseltamivir]].

---

### **Mnemonic for Amantadine**
To easily recall the mechanisms, uses, and adverse effects, use the mnemonic **"A MAN TA D I N E"**:

* **A** - **A**ntiviral (only Influenza A) & **A**ntiparkinsonian
* **M** - **M**2 protein blocker (virus) / **M**otor fluctuations reversed
* **A** - **A**nticholinergic side effects (dry mouth, urinary retention)
* **N** - **N**MDA receptor antagonist (Parkinson's mechanism)
* **T** - **T**eratogenic (Contraindicated in pregnancy)
* **A** - **A**gitation, Ataxia, and acute toxic psychosis
* **D** - **D**opamine release increased
* **I** - **I**nsomnia
* **N** - **N**ausea
* **E** - **E**dema and **E**rythema (specifically, Livedo reticularis)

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
