---
status: pending
tags: []
subject: Anesthesia
topic: Medical Gases And Supply Systems
up: 39
---

# Enflurane

# Enflurane (Inhalational Anesthetic)

## Introduction and Historical Context
Enflurane is a halogenated ether (fluorinated hydrocarbon) introduced into clinical anesthetic practice in 1972. It was developed to replace older, highly combustible agents like ether and cyclopropane, bringing the advantage of being nonflammable at clinical concentrations and having a non-pungent odor. Despite its early popularity in North America, enflurane is **no longer used in modern clinical practice** and has been made obsolete by newer, safer agents like sevoflurane, desflurane, and isoflurane. 

Enflurane is a chemical isomer of isoflurane, meaning they share the exact same molecular weight and chemical formula, but their atoms are arranged differently, leading to distinct pharmacokinetic and pharmacodynamic properties.

***

## Physical and Pharmacokinetic Properties

| Property | Clinical Value / Description |
| --- | --- |
| **Classification** | Halogenated Ether (Fluorinated Hydrocarbon) <br> Isomer of Isoflurane |
| **MAC (Minimum Alveolar Concentration)** | ~1.63% to 1.68% (Moderate potency) |
| **Blood/Gas Partition Coefficient** | 1.9 (Slower induction/recovery than modern agents) |
| **Vapor Pressure** | 172 mm Hg (at 20°C) |
| **Brain/Blood Partition Coefficient** | 1.5 |
| **Fat/Blood Partition Coefficient** | 36 |
| **Molecular Weight** | 184.5 g/mol |

***

## Systemic Effects and Clinical Pharmacology

### 1. Central Nervous System (CNS) - *The "Epileptogenic" Anesthetic*
Enflurane is unique among volatile anesthetics for its profound and potentially dangerous effects on the central nervous system. 
*   **Epileptogenic Potential:** Enflurane is highly epileptogenic. During deep anesthesia, especially when combined with **hypocapnia** (due to hyperventilation), enflurane produces a distinct **spike-and-wave pattern on the electroencephalogram (EEG)**. This can progress to overt tonic-clonic seizures. 
*   **Cerebrospinal Fluid (CSF) Dynamics:** It has a highly unfavorable effect on CSF dynamics. It actively **increases the secretion/production of CSF** while simultaneously **increasing the resistance to CSF outflow** (decreasing absorption).
*   **Intracranial Pressure (ICP):** Like other volatile agents, it is a cerebral vasodilator, meaning it increases cerebral blood flow (CBF) and subsequently raises Intracranial Pressure (ICP). 

### 2. Cardiovascular System (CVS)
*   **Myocardial Depression:** Enflurane significantly depresses myocardial contractility, decreasing overall cardiac output. 
*   **Systemic Vascular Resistance (SVR) & Blood Pressure:** It decreases SVR, leading to a dose-dependent drop in mean arterial pressure.
*   **Heart Rhythm:** Unlike halothane, enflurane **does not sensitize the myocardium to catecholamines** (e.g., epinephrine), reducing the risk of ventricular dysrhythmias when exogenous epinephrine is administered. 

### 3. Respiratory System
*   **Ventilatory Depression:** It produces significant dose-dependent respiratory depression. As with most volatile agents, it typically causes an increase in respiratory rate but a marked decrease in tidal volume, leading to an overall decrease in minute ventilation. 

### 4. Renal System - *The "Nephrotoxic" Risk*
*   **Fluoride Accumulation:** Enflurane is metabolized by the liver via cytochrome P-450 enzymes into inorganic fluoride. 
*   **Toxicity Thresholds:** After 2.5 to 3.0 MAC-hours of exposure, enflurane produces inorganic fluoride levels around **20 to 25 µmol/L**. 
*   **Renal Failure:** Due to slow excretion, this inorganic fluoride can accumulate in the renal tubules, creating a significant risk for nephrotoxicity (vasopressin-resistant polyuric renal failure), especially during prolonged surgical procedures or in patients with pre-existing kidney disease.

***

## Interaction with Carbon Dioxide Absorbents
When exposed to **desiccated (dry) CO2 absorbents** (such as soda lime or barium hydroxide lime), enflurane undergoes degradation to produce **carbon monoxide (CO)**. This is a highly exothermic reaction that poses a risk for occult intraoperative carbon monoxide poisoning. 

***

## Why is Enflurane Obsolete? (Key Exam Takeaway)
Enflurane was officially phased out of modern clinical practice because its disadvantages far outweighed its benefits compared to newer agents (like isoflurane and sevoflurane). 

**Mnemonic to remember why Enflurane is obsolete: E.N.F.L.U.**
*   **E** - **Epileptogenic**: Causes tonic-clonic seizures and spike-wave EEG patterns (especially with hyperventilation/hypocapnia).
*   **N** - **Nephrotoxic**: Metabolized to inorganic fluoride (20-25 µmol/L) which accumulates and damages renal tubules.
*   **F** - **Fluid (CSF) Overload**: Increases CSF production and increases resistance to CSF drainage. 
*   **L** - **Lowers Cardiac Output**: Significant direct myocardial depression.
*   **U** - **Unused today**: Replaced globally by safer alternatives.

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
