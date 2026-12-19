---
status: pending
tags: []
subject: Pharmacology
topic: Sedative Hypnotics
up: 400
---

# Barbiturates - Ultra Short Acting

### Ultra-Short Acting Barbiturates

Ultra-short acting barbiturates are highly lipid-soluble central nervous system depressants that are primarily utilized for the rapid induction of general anesthesia. The most commonly used agents in this clinical category include thiopental ([[thiopentone sodium]]), methohexital (methohexitone), and thiamylal. 

### Pharmacokinetics and the "Redistribution" Phenomenon

*   **Onset of Action:** The onset of action is extremely rapid, occurring in less than 1 minute. Their high lipid solubility allows them to quickly cross the Blood-Brain Barrier and depress [[central nervous system]] function.
*   **Duration of Action:** The clinical effect after a single bolus dose is very brief, typically lasting only 5 to 8 minutes.
*   **Termination of Action:** The action of a single intravenous dose is terminated by **redistribution**, rather than by hepatic metabolism or [[Excretion of Drugs#Renal Excretion|renal excretion]]. 
    *   Initially, the highly lipophilic drug floods well-perfused organs such as the brain, liver, and [[heart]]. 
    *   As plasma levels rapidly fall, the drug diffuses out of the brain and redistributes into less well-perfused compartments, namely skeletal muscle and adipose tissue.
*   **Accumulation:** Because these drugs are metabolized slowly, repeated doses or continuous infusions will saturate the peripheral tissue compartments. Once adipose tissue is saturated, redistribution cannot occur, leading to drug accumulation, prolonged CNS depression, and significantly delayed recovery.

> [!warning] Diagram Alert
> A line graph demonstrating the rapid peak of thiopental in the blood and brain, followed by a steep decline in brain concentration as the drug redistributes and accumulates progressively in skeletal muscle and adipose tissue.

### Mechanism of Action

*   **GABAA receptor Modulation:** [[Barbiturates]] bind to a specific allosteric site on the GABAA receptor that is distinct from the binding site of [[benzodiazepines]].
*   **Prolonged Channel Opening:** They potentiate GABAergic transmission by increasing the *duration* of chloride channel openings, leading to hyperpolarization and decreased neuronal excitability.
*   **Direct GABA-mimetic Action:** At higher anesthetic concentrations, ultra-short acting barbiturates can directly activate and open the chloride channels even in the complete absence of [[Gamma-Aminobutyric Acid|GABA]].
*   **Inhibition of Excitatory Pathways:** They additionally block excitatory glutamate receptors (such as the AMPA receptor and kainate receptor) and inhibit voltage-activated [[Methods of Transport Across cell Membrane|calcium channels]], which decreases neurotransmitter release.

### Specific Agents and Clinical Uses

#### 1. Thiopental (Thiopentone)
*   **Chemistry:** It is an ultra-short-acting thiobarbiturate, meaning the oxygen at the C2 position of the barbituric acid ring is replaced by sulfur, drastically increasing its lipid solubility.
*   **Clinical Uses:**
    *   **Anesthetic Induction:** Used extensively as an intravenous agent for the induction of general anesthesia.
    *   **Refractory Seizures:** Utilized in the emergency management of [[Treatment of Epilepsies#Status Epilepticus|status epilepticus]] when patients fail to respond to other agents.
    *   **Psychiatry:** Subanesthetic doses have been employed historically for narcoanalysis.
*   **Key Characteristics:** It is a potent anesthetic but a very weak analgesic, meaning supplementary analgesic administration is required during surgery. It also possesses poor muscle relaxant properties. 

#### 2. Methohexital (Methohexitone)
*   **Chemistry:** It is an oxybarbiturate with an extremely rapid onset.
*   **Potency:** It is approximately three times more potent than thiopental.
*   **Clinical Uses:** It is the induction agent of choice for **electroconvulsive therapy** (ECT).
*   **Key Characteristics:** Unlike other barbiturates that suppress seizures, methohexital can increase ictal activity and lower the seizure threshold, making it ideal for procedures like ECT where inducing a controlled seizure is the goal.

### Adverse Effects & Toxicity

*   **Central Nervous System:** Causes profound, dose-dependent CNS depression ranging from sedation to hypnosis, anesthesia, coma, and ultimately death. Methohexital may also cause excitatory symptoms upon induction, such as muscle tremors, twitching, and hiccups.
*   **Respiratory System:** These agents are potent respiratory depressants. Induction doses decrease minute ventilation and tidal volume, potentially leading to apnea. They also provoke airway reflexes, leading to coughing, sneezing, and laryngospasm.
*   **Cardiovascular System:** They induce dose-dependent [[Postural Hypotension|hypotension]] primarily via severe venodilation (decreasing [[venous return]] and preload) and a direct negative inotropic effect on the myocardium. Compensatory reflex [[tachycardia]] may occur.
*   **Vascular Complications:** Accidental intra-arterial injection of thiobarbiturates is highly dangerous due to their extreme alkalinity (pH 10.5-11), causing severe local [[inflammation]], vasospasm, and potentially irreversible [[gangrene]] of the limb.
*   **Allergic Reactions & Histamine Release:** They can trigger direct histamine release from mast cells, provoking bronchospasm (especially hazardous in patients with [[bronchial asthma]]) and [[urticaria]].

### Contraindications

*   **[[Acute Intermittent Porphyria]] (AIP) & Variegate Porphyria:** This is an **absolute contraindication**. Barbiturates induce the mitochondrial enzyme **delta-aminolevulinic acid synthase** ([[ALA synthase]]). This rapidly accelerates the synthesis of [[porphyrins]], precipitating potentially fatal attacks of [[porphyria]].
*   **Hypovolemic Shock or Cardiovascular Compromise:** Severely impairs cardiovascular compensation due to extreme venodilation and blunting of the [[baroreceptor reflex]].

---

**Mnemonic to remember the key features and dangers of Thiopental:**
**THIOPENT**
*   **T** - **T**hrombosis/Tissue necrosis (from accidental intra-arterial injection)
*   **H** - **H**istamine release (avoid in asthmatics)
*   **I** - **I**nduces enzymes (ALA synthase & CYP450)
*   **O** - **O**utput (Cardiac) decreases (causes hypotension)
*   **P** - **P**orphyria (Absolute contraindication)
*   **E** - **E**xtra short duration
*   **N** - **N**o pain relief (poor analgesic)
*   **T** - **T**ermination of action via **Redistribution**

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
