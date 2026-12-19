---
status: pending
tags: []
subject: Pharmacology
topic: General Anaesthetics
up: 383
---

# Sevoflurane

### **Overview of Sevoflurane**
Sevoflurane is a clear, colorless, and highly volatile halogenated hydrocarbon anesthetic used widely for both the induction and maintenance of general anesthesia. It has largely replaced [[halothane]] as the preferred agent for inhalational induction, particularly in pediatric patients, due to its pleasant smell, rapid onset, and lack of airway irritation.

*   **State at Room Temperature:** Volatile liquid (must be stored in sealed bottles).
*   **Flammability:** Nonflammable and nonexplosive in mixtures of air or oxygen.
*   **Blood-Gas Partition Coefficient:** Low (0.63-0.69), which enables rapid induction of anesthesia and rapid changes in anesthetic depth.
*   **Minimum Alveolar Concentration (MAC):** Approximately 1.4% to 3.3% (varies by age).

---

### **Pharmacokinetics and Metabolism**
Because of its low solubility in [[blood]] and tissues, sevoflurane achieves a rapid alveolar concentration equilibrium, allowing for swift onset and quick recovery. 

*   **Metabolism:** Approximately 2% to 5% of the absorbed dose is metabolized in the liver by the cytochrome P450 enzyme CYP2E1. 
*   **Metabolites:** The primary metabolic products are hexafluoroisopropanol and inorganic fluoride. Despite the release of inorganic fluoride ions, plasma levels generally remain below the threshold for nephrotoxicity.
*   **Excretion:** The vast majority of the drug is rapidly exhaled unchanged through the [[Anantomical development of lungs|lungs]].

> [!warning] Diagram Alert
> Flowchart illustrating the uptake of Sevoflurane through the lungs, hepatic metabolism via CYP2E1 into hexafluoroisopropanol and inorganic fluoride, and its interaction with CO2 absorbents inside the anesthesia circuit.

---

### **Systemic Effects of Sevoflurane**

#### **1. Cardiovascular System**
*   **Blood Pressure:** Produces a concentration-dependent decrease in arterial blood pressure primarily through systemic vasodilation.
*   **Cardiac Output (CO):** Modest dose-dependent decrease in [[cardiac output]].
*   **Heart Rate:** Does *not* produce reflex [[tachycardia]] or sympathetic stimulation. This makes it a preferable agent for patients prone to myocardial ischemia.
*   **Arrhythmogenicity:** Low risk of sensitizing the myocardium to [[catecholamines]]; lacks the arrhythmia-precipitating propensity seen with older anesthetics.

#### **2. Respiratory System**
*   **Ventilation:** Causes a concentration-dependent reduction in tidal volume and a compensatory increase in respiratory rate. The net effect is a reduction in minute ventilation and an increase in arterial CO2 tension (PaCO2).
*   **Airway Irritation:** *Non-pungent* and non-irritating to the tracheobronchial tree.
*   **Bronchodilation:** It is a highly potent bronchodilatorâ€”considered the most effective clinical bronchodilator among modern inhalational anesthetics. Ideal for patients with [[bronchial asthma]] or reactive airway disease.

#### **3. Central Nervous System (CNS)**
*   **Cerebral Blood Flow (CBF) & Intracranial Pressure (ICP):** Causes cerebral vasodilation, which can increase cerebral blood flow and intracranial pressure in patients with poor intracranial compliance.
*   **Cerebral Metabolic Rate (CMRO2):** Decreases the cerebral metabolic rate of oxygen consumption.
*   **EEG Changes:** Can occasionally produce epileptiform patterns on an [[electroencephalogram]] (EEG), though it is generally safe.
*   **CO2 Responsiveness:** The vasoconstrictive response to [[hypocapnia]] is preserved, meaning hyperventilation can effectively prevent rises in ICP.

#### **4. Musculoskeletal System**
*   Produces direct skeletal muscle relaxation.
*   Potentiates the effects of both depolarizing neuromuscular blockers and nondepolarizing neuromuscular blockers.

---

### **Systemic Effects Summary Table**

| Organ System | Specific Pharmacodynamic Effect |
| :--- | :--- |
| **Cardiovascular** | â†“ Blood pressure (vasodilation), â†“ Cardiac output, Stable heart rate (no tachycardia) |
| **Respiratory** | â†“ Tidal volume, â†‘ Respiratory rate, â†“ Minute ventilation, Strong bronchodilation |
| **Neurological** | â†“ CMRO2, â†‘ Cerebral blood flow, â†‘ Intracranial pressure |
| **Muscular** | Muscle relaxation, potentiation of neuromuscular blocking agents |

---

### **Adverse Effects and Toxicity**

#### **1. Compound A Formation and Nephrotoxicity**
*   **Mechanism:** Sevoflurane can undergo an exothermic degradation reaction when it comes into contact with soda lime (a carbon dioxide absorbent used in anesthesia circuits). 
*   **Toxic Product:** This reaction produces **Compound A** (pentafluoroisopropenyl fluoromethyl ether), which has been linked to dose-dependent renal injury in animal models.
*   **Clinical Precaution:** To prevent the accumulation of Compound A, the FDA recommends using fresh gas flows of at least 1 to 2 L/min and avoiding exposures exceeding 2 MAC-hours. It should *not* be used in a fully closed circuit.

#### **2. Carbon Monoxide Production and Fire Risk**
*   Reaction with highly desiccated (dried out) CO2 absorbents can produce [[carbon monoxide]] and extreme heat, occasionally leading to spontaneous ignition, airway burns, or explosions in the anesthesia machine.

#### **3. Emergence Delirium**
*   Particularly common in pediatric populations, sevoflurane anesthesia is associated with emergence delirium (agitation, crying, thrashing) upon waking. It is short-lived and leaves no long-term sequelae. 

#### **4. Malignant Hyperthermia**
*   Like all halogenated hydrocarbon anesthetics, sevoflurane is a known triggering agent for [[malignant hyperthermia]] in genetically susceptible individuals (e.g., those with a ryanodine receptor mutation). 
*   **Antidote:** Immediate administration of intravenous dantrolene.

---

### **Clinical Indications**
*   **Inhalational Induction:** Drug of choice for mask induction in children and adults due to its sweet odor and non-pungent nature.
*   **Maintenance of Anesthesia:** Often used for maintenance following an intravenous induction (e.g., with [[propofol]]).
*   **Outpatient/Day-Care Surgery:** Rapid recovery profile makes it highly suitable for ambulatory surgical procedures.

---

### **Mnemonic for Sevoflurane**

Remember the word **SEVO**:
*   **S**mooth and rapid induction/recovery (Low blood solubility)
*   **E**mergence delirium (Common in pediatric patients)
*   **V**olatile, sweet-smelling liquid (No airway irritation)
*   **O**pen airways (Potent bronchodilator)

---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
