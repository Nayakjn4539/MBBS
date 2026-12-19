---
status: pending
tags: []
subject: Pharmacology
topic: General Anaesthetics
up: 386
---

# Propofol

**Propofol** is a widely used, rapidly acting **intravenous anaesthetic** employed for both the induction and maintenance of **general anaesthesia**. It is a small, hydrophobic substituted aromatic compound.

#### Formulation
Because of its high lipid solubility and poor water solubility, propofol is formulated as a 1% oil-in-water emulsion for intravenous (i.v.) administration. 

#### Mechanism of Action
*   **Primary Action:** Propofol primarily acts by enhancing inhibitory neurotransmission. It binds to specific allosteric sites on **GABAA receptors** (specifically the $\beta$3 subunit for hypnosis and $\beta$2 subunit for sedation), which increases **chloride conductance** and leads to the hyperpolarization of neurons.
*   **Secondary Actions:** It may also enhance **glycine-mediated inhibition** in the spinal cord and medulla, and block **voltage-gated sodium channels**.

#### Pharmacokinetics
*   **Onset:** Very rapid onset of action (within seconds/one arm-brain circulation time) due to its high lipophilicity, allowing it to quickly cross the **Blood-Brain Barrier** and enter the highly perfused central nervous system (CNS).
*   **Duration and Termination:** It has a short duration of action (distribution half-life of 2–4 minutes). The termination of the anaesthetic effect after a single bolus is primarily due to **redistribution** from the brain to less well-perfused tissues like skeletal muscle and adipose tissue, rather than by metabolism.
*   **Metabolism & Excretion:** It is extensively metabolized in the liver (mainly by UDP-glucuronosyltransferases to inactive conjugates) and excreted rapidly in the urine. The elimination half-life is approximately 100 minutes. 
*   **Protein Binding:** Highly bound to plasma proteins (98%). 
*   **Placental Transfer:** It crosses the placental barrier and can be used in pregnant women.

#### Clinical Uses
*   **Induction of anaesthesia** and **maintenance of anaesthesia**. It can be given as repeated boluses or a continuous i.v. infusion (Total Intravenous Anaesthesia or TIVA).
*   **Day care surgery** / Outpatient procedures: Highly suitable due to rapid recovery and minimal residual (hangover) impairment.
*   **Conscious sedation**: Used for diagnostic procedures (e.g., endoscopies) and for sedating intubated patients in the **Intensive Care Unit** (ICU).
*   **[[Treatment of Epilepsies#Status Epilepticus|Status epilepticus]]**: Utilized when seizures are not controlled by standard first-line drugs.

#### Advantages
*   **Antiemetic property**: It actively reduces the incidence of **postoperative nausea and vomiting** (PONV), making it highly acceptable to patients.
*   **Smooth Induction and Recovery:** Induction is rapid, and recovery is smooth with minimal confusion.
*   **Asthma friendly:** It does not irritate the air passages and is a potent bronchodilator; hence, it is the induction agent of choice in patients with **[[bronchial asthma]]**.
*   **Neuroprotection:** It decreases **cerebral blood flow** (CBF), **cerebral metabolic rate** of oxygen consumption ($CMR_{O_2}$), and **intracranial pressure** (ICP), making it useful for neurosurgery or patients at risk for cerebral ischaemia.

#### Adverse Effects & Disadvantages
*   **Cardiovascular depression**: Produces a profound, dose-dependent fall in blood pressure. This is primarily due to systemic **vasodilatation** (venodilation) and a mild depression of myocardial contractility. It also blunts the baroreceptor reflex, meaning heart rate usually remains unchanged or decreases despite the hypotension.
*   **Respiratory depression**: Causes significant respiratory depression, decreasing minute ventilation and tidal volume. An **induction apnoea** lasting around 1 minute is very common.
*   **Pain on injection:** Transient pain at the i.v. injection site is frequent. It can be minimized by injecting into larger veins or by premedication/co-administration with **[[lidocaine]]**.
*   **Excitatory phenomena:** Occasionally causes involuntary muscle twitching, spontaneous movements, yawning, and hiccups during induction.
*   **Metabolic Effects:** High doses can cause acidosis and elevate blood lipid levels.

#### Propofol Infusion Syndrome (PRIS)
**Propofol infusion syndrome** is a rare but potentially fatal complication associated with prolonged, high-dose infusions of propofol, particularly in young children or patients with head injuries. 
*   **Clinical Features:** Characterized by severe metabolic acidosis, hyperlipidemia, **[[rhabdomyolysis]]**, and hepatomegaly (liver enlargement).

---

### Summary Table

| Feature | Description |
| :--- | :--- |
| **Class** | Intravenous general anaesthetic |
| **Mechanism** | Enhances GABA actions at $GABA_A$ receptors; increases $Cl^-$ influx |
| **Kinetics** | Highly lipophilic, ultra-short acting, terminated by redistribution |
| **Major Uses** | Induction & maintenance of anaesthesia, day care surgery, ICU sedation |
| **Key Benefits** | Rapid smooth recovery, antiemetic, safe in asthmatics |
| **Key Side Effects**| Hypotension, respiratory depression/apnoea, pain on injection |
| **Severe Toxicity** | Propofol infusion syndrome (PRIS) |

> **Mnemonic:**
> **PROPOFOL**
> **P** - Popular for outpatient surgeries 
> **R** - Rapid acting
> **O** - Outpatient / OP procedures preferred
> **P** - Pain on injection
> **O** - anti-Ometic (Antiemetic)
> **F O L** - **F**alls **O**n **L**ow (causes a FALL in BP)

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
