---
status: pending
tags: []
subject: Pharmacology
topic: General Anaesthetics
up: 385
---

# Thiopentone Sodium

### Overview and Classification
Thiopentone sodium (also known as thiopental) is a highly lipid-soluble, ultra short-acting barbiturate. It is administered intravenously and is historically one of the most widely used inducing agents for general anaesthesia. It is supplied as a racemic mixture and formulated as a sodium salt with 6% sodium carbonate, making the reconstituted solution highly alkaline (pH 10.5-11). 

### Mechanism of Action
Thiopentone sodium exerts its anesthetic effect by acting on the central nervous system at the GABAA receptor complex:
1. **GABA Facilitation:** It enhances the inhibitory action of [[gamma-aminobutyric acid]] (GABA) by increasing the duration of chloride channel opening.
2. **Hyperpolarization:** The increased chloride influx leads to neuronal hyperpolarization, dampening post-synaptic neuronal excitability and depressing overall CNS activity.
3. **High Dose Effect:** At high concentrations, it can directly increase chloride conductance (GABA-mimetic action) and inhibit excitatory glutamate receptors.

> [!warning] Diagram Alert
> mechanism of action of barbiturates at the GABAA receptor chloride channel complex

### Pharmacokinetics and "Redistribution"
The pharmacokinetic profile of thiopentone is characterized by its rapid onset, short duration of action, and a unique mechanism of effect termination.
*   **Onset of Action:** Extremely rapid (20-30 seconds), corresponding to one arm-brain circulation time.
*   **Duration of Action:** Very brief (4-7 minutes) following a single bolus dose.
*   **Termination of Action (Redistribution):** The rapid awakening after a single dose is **not** due to metabolism, but due to **redistribution**. The highly lipid-soluble drug initially floods highly perfused organs (the brain, [[heart]], and liver). As plasma levels drop, the drug rapidly diffuses out of the brain and redistributes into less vascular, bulky compartments like skeletal muscle and adipose tissue.
*   **Metabolism and Elimination:** Hepatic metabolism is slow (about 15% per hour). Repeated doses or continuous infusions cause the drug to accumulate in adipose tissue, leading to saturation of metabolic enzymes (zero-order kinetics). This results in a prolonged "hangover" effect and extended periods of unconsciousness.

> [!warning] Diagram Alert
> graph showing the redistribution of thiopentone from the brain to skeletal muscle and adipose tissue over time

### Pharmacological Actions by System

| Organ System | Pharmacological Effects |
| :--- | :--- |
| **Central Nervous System** | Produces rapid unconsciousness. Acts as a potent anesthetic but is a very poor analgesic and poor muscle relaxant. Markedly decreases cerebral blood flow (CBF), cerebral metabolic rate of O2 (CMRo2), and intracranial pressure (ICP). |
| **Cardiovascular System** | Causes dose-dependent [[Postural Hypotension\|hypotension]] primarily via venodilation and a direct negative inotropic effect. Blunts the [[baroreceptor reflex]], though a compensatory reflex [[tachycardia]] may still occasionally occur. |
| **Respiratory System** | Potent respiratory depressant. Decreases tidal volume and minute ventilation, potentially leading to apnea. Diminishes reflex responses to [[hypoxia]] and hypercarbia. |

### Therapeutic Uses
*   **Induction of Anaesthesia:** Used as a rapid intravenous induction agent prior to the administration of inhalational anesthetics.
*   **Status Epilepticus:** Used to terminate refractory [[Treatment of Epilepsies#Status Epilepticus|status epilepticus]] and control convulsions when standard first-line antiepileptics fail.
*   **Raised Intracranial Pressure:** Employed in neuroanesthesia to lower elevated intracranial pressure due to its ability to reduce cerebral blood flow and brain oxygen consumption.
*   **Medicolegal Use / Psychiatry:** Used in subanaesthetic doses for narcoanalysis (often termed a "truth serum") to produce altered consciousness and remove psychological guarding.

### Adverse Effects and Complications
*   **Respiratory & Airway:** Respiratory depression, apnea, and laryngospasm (especially if secretions are present). It can provoke histamine release from mast cells, leading to bronchospasm and wheezing.
*   **Cardiovascular:** Severe hypotension, particularly in patients with hypovolemia, cardiomyopathy, or impaired sympathetic tone.
*   **Local Tissue Toxicity:** 
    *   *Extravasation:* Causes intense pain, [[tissue necrosis]], and [[gangrene]] due to extreme alkalinity.
    *   *Intra-arterial Injection:* A catastrophic emergency causing severe vasospasm, [[thrombosis]], and potential loss of the limb. 
*   **Postoperative:** Long-lasting hangover effect and shivering/tremors during recovery.

### Contraindications
*   **Acute Intermittent Porphyria (Absolute Contraindication):** Barbiturates induce the enzyme [[ALA synthase]], which can trigger a fatal attack of [[porphyria]].
*   **Asthma:** Relative contraindication due to the risk of drug-induced histamine release and subsequent bronchospasm.
*   **Shock and Hypovolemia:** Can cause precipitous cardiovascular collapse.

### Drug Interactions
*   **Chemical Incompatibility:** Thiopentone sodium precipitates in acidic solutions. It must **not** be mixed in the same syringe or IV line with acidic drugs, such as succinylcholine or other neuromuscular blocking agents.

### Mnemonic for Thiopentone Sodium
Remember the word **THIOP** for its key features and risks:
*   **T** - **T**ruth serum / **T**issue necrosis (if injected outside the vein)
*   **H** - **H**angover effect / **H**istamine release / **H**ypotension
*   **I** - **I**nduction agent / **I**CP is decreased
*   **O** - **O**ut of the brain fast (**Redistribution**)
*   **P** - **P**orphyria (Absolute contraindication!)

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
