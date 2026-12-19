---
status: pending
tags: []
subject: Pharmacology
topic: General Anaesthetics
up: 382
---

# Desflurane

**Desflurane** is a highly fluorinated, volatile liquid belonging to the class of halogenated hydrocarbon anesthetics. It is structurally a congener of [[isoflurane]] but features unique physical and pharmacokinetic properties that make it particularly valuable in modern general anesthesia, notably for outpatient surgery (day-case surgery) due to its exceptionally rapid onset and recovery profile.

#### Physical and Pharmacokinetic Properties
Due to its unique physical properties, desflurane requires a specially heated, pressurized vaporizer for precise delivery, as it is highly volatile at room temperature.

| Property | Value/Characteristic | Clinical Significance |
| :--- | :--- | :--- |
| **Minimum Alveolar Concentration (MAC)** | 5.2 - 9.2 vol% | Lower potency compared to isoflurane; requires a higher delivered concentration. |
| **Vapor Pressure** | 669 mmHg (at 20°C) | Highly volatile; boils near room temperature. |
| **Blood/Gas Partition Coefficient** | 0.424 | Very low solubility in blood. Allows extremely rapid induction, depth adjustment, and recovery. |
| **Brain/Blood Partition Coefficient** | 1.3 | Reaches equilibrium rapidly in the central nervous system. |
| **Metabolism** | < 0.02% | Negligible hepatic metabolism; eliminated almost entirely unchanged via exhalation. Low risk of [[Alcohol Toxicity\|hepatotoxicity]] or nephrotoxicity. |

#### Mechanism of Action
Like most inhalational anesthetics, the precise mechanism involves multiple targets in the [[central nervous system]]:
* **Potentiation of Inhibitory Pathways:** Enhances the sensitivity of GABA_A receptors to the inhibitory neurotransmitter [[gamma-aminobutyric acid]] (GABA), increasing chloride influx and hyperpolarizing neurons.
* **Potentiation of Glycine Receptors:** Further contributes to neuronal inhibition in the spinal cord and medulla.
* **Inhibition of Excitatory Pathways:** Depresses excitatory transmission by blocking NMDA receptors and nicotinic acetylcholine receptors.

#### Clinical Uses
* **Maintenance of Anesthesia:** Usually administered after an initial induction with an intravenous anesthetic (e.g., [[propofol]] or thiopentone). 
* **Outpatient Surgery:** Preferred for short, ambulatory procedures because of its rapid wash-in and wash-out, allowing the patient to regain cognitive and motor functions quickly and be discharged earlier.

#### Systemic Effects and Adverse Reactions

**1. Respiratory System (Major Limiting Factor)**
* **Airway Irritant:** Desflurane is highly pungent and irritates the [[tracheobronchial tree]]. It frequently provokes coughing, breath-holding, excessive salivation, and laryngospasm.
* *Clinical implication:* **Contraindicated for inhalational induction** in both adults and children.
* **Ventilatory Drive:** Causes a concentration-dependent decrease in tidal volume and an increase in respiratory rate, leading to depressed minute ventilation and an elevated arterial CO2 tension (hypercarbia) at concentrations > 1 MAC.
* Acts as a bronchodilator but its irritant properties overshadow this benefit during induction.

**2. Cardiovascular System**
* **Hypotension:** Produces a dose-dependent decrease in [[blood pressure]] due to marked reduction in systemic vascular resistance.
* **[[Cardiac Output]]:** Generally well-preserved.
* **Sympathetic Stimulation:** Abrupt increases in the concentration of desflurane can trigger transient but significant [[Autonomic Nervous System|sympathetic nervous system]] stimulation, leading to [[tachycardia]] and hypertension. This must be avoided in patients with severe coronary artery disease.

**3. Central Nervous System**
* Decreases cerebral metabolic rate of oxygen (CMRo2) and cerebral vascular resistance.
* Can cause cerebral vasodilation leading to increased intracranial pressure (ICP) in patients with poor intracranial compliance.
* Preserves the vasoconstrictive response to [[hypocapnia]]; thus, ICP spikes can be mitigated by hyperventilation.
* Produces burst suppression on the [[electroencephalogram]] at ~2 MAC.

**4. Musculoskeletal System**
* Causes direct skeletal muscle relaxation.
* Strongly potentiates the effects of both depolarizing and nondepolarizing neuromuscular blocking agents.

#### Special Precautions and Toxicities
* **[[Carbon Monoxide]] Production:** Desflurane is notorious for degrading into substantial quantities of carbon monoxide when passed through desiccated (dry) CO2 absorbents (like soda lime) within the anesthesia machine circuit. *Prevention:* Ensure fresh, well-hydrated CO2 absorbent is used.
* **[[Malignant Hyperthermia]]:** Like all volatile halogenated anesthetics, desflurane is a triggering agent for this rare, life-threatening hypermetabolic crisis in genetically susceptible individuals.

> [!warning] Diagram Alert
> Flowchart illustrating the reaction of desflurane with desiccated CO2 absorbent leading to carbon monoxide production and the preventive role of hydrated soda lime

#### Helpful Mnemonic: **DES**flurane
* **D** - **D**esiccated CO2 absorbent creates CO (Carbon Monoxide).
* **E** - **E**xtremely fast induction and recovery (low blood/gas solubility).
* **S** - **S**ympathetic stimulation (tachycardia) occurs if concentration is increased abruptly; **S**mells bad (pungent airway irritant—avoid for induction).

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
