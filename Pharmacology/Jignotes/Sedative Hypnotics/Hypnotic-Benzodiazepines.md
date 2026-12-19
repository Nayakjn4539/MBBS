---
status: pending
tags: []
subject: Pharmacology
topic: Sedative Hypnotics
up: 402
Date: 2026-12-01
Time: 23:19
video link:
---
# Hypnotic-Benzodiazepines
### Definitions
A **sedative** is a drug that produces a calming or quietening effect and reduces excitement, which may induce drowsiness.
A **hypnotic** is a drug that induces sleep resembling natural sleep. Both sedation and hypnosis represent different, dose-dependent grades of central nervous system depression.

### Classification of Benzodiazepines (Hypnotics)
[[Benzodiazepines]] are classified based on their pharmacokinetic half-life, which dictates their specific clinical utility. 

| Class                                   | Examples                                                                          | Clinical Indications for Sleep                 |
| :-------------------------------------- | :-------------------------------------------------------------------------------- | :--------------------------------------------- |
| **Long-acting** (tÂ½ 30-100 hrs)        | Flurazepam, [[Anticonvulsants\|Diazepam]], Nitrazepam, Quazepam                   | Chronic insomnia, frequent nocturnal awakening |
| **Intermediate-acting** (tÂ½ 10-20 hrs) | [[Barbiturates and Benzodiazepines\|Alprazolam]], Temazepam, Estazolam, Lorazepam | Sleep maintenance                              |
| **Short-acting** (tÂ½ < 10 hrs)         | Triazolam, Midazolam                                                              | Sleep onset difficulty                         |

### Mechanism of Action
> [!warning] Diagram Alert
> Structure and mechanism of action of the GABAA receptor chloride channel complex showing Benzodiazepine binding sites

*   Benzodiazepines exert their effects by binding to a specific, high-affinity allosteric site located at the interface of the $\alpha$ subunit and $\gamma$ subunit on the GABAA receptor.
*   The GABAA receptor is a pentameric ligand-gated chloride ion channel.
*   Binding of the drug enhances the affinity and binding of [[Gamma-aminobutyric acid]] (GABA), which is the major inhibitory neurotransmitter in the [[central nervous system]].
*   This specifically increases the *frequency* of chloride channel openings (unlike [[barbiturates]], which prolong the duration of opening).
*   The resulting influx of chloride ions causes hyperpolarization of the neuron membrane, which decreases neurotransmission by inhibiting the formation of action potentials.

### Effects on Sleep Architecture
*   Decrease sleep latency (the time taken to fall asleep).
*   Increase the total duration of sleep, particularly in patients who normally sleep less than 6 hours.
*   Reduce the proportion of [[rapid eye movement sleep]] (REM sleep), though to a lesser extent than other hypnotics like barbiturates.
*   Significantly reduce the proportion of slow-wave sleep (Stages 3 and 4).
*   Abrupt discontinuation after prolonged use can lead to a rebound increase in REM sleep and nightmares.

### Pharmacokinetics
*   **Absorption:** Most agents are well absorbed when administered orally, and their lipid solubility dictates the rapid rate of entry into the central nervous system.
*   **Metabolism:** Extensively metabolized in the liver by the cytochrome P450 system (especially CYP3A4 and CYP2C19). Many undergo conversion into active metabolites with long half-lives, which can lead to cumulative effects and residual daytime sedation upon repeated administration. 
*   **Excretion:** Inactive conjugated metabolites are excreted primarily in the urine.

> **Mnemonic for BZDs directly conjugated (Bypassing Phase I Metabolism):**
> **OTL** (Outside The Liver)
> *   **O**xazepam
> *   **T**emazepam
> *   **L**orazepam
> *(Note: These drugs do not produce active metabolites, making them safer choices for the elderly or patients with [[Chronic Liver Disease|liver disease]].)*

### Therapeutic Uses
Because they do not produce true general anesthesia and have a high therapeutic index, benzodiazepines are highly versatile.

> **Mnemonic for Uses of BZDs:** **AC DIAZEPAM**
> *   **A**nxiolytic (highly effective for anxiety states and panic attacks)
> *   **C**onscious sedation (to facilitate procedures like endoscopy or cardiac catheterization)
> *   **D**iagnostic and minor operative procedures
> *   **I**nsomnia (short-term hypnotic management)
> *   **A**lcohol withdrawal symptoms (using long-acting agents like Chlordiazepoxide and Diazepam to prevent withdrawal seizures)
> *   **P**reanaesthetic medication (using Midazolam to induce [[anterograde amnesia]] and sedation)
> *   **A**nticonvulsant (Intravenous Diazepam or Lorazepam are drugs of choice for terminating [[Treatment of Epilepsies#Status Epilepticus|status epilepticus]])
> *   **M**uscle relaxant (centrally acting agents to treat spasticity and muscle spasms)

### Adverse Effects
*   **CNS Depression:** Daytime drowsiness, confusion, dizziness, and ataxia (especially problematic in the elderly).
*   **Cognitive Impairment:** Anterograde amnesia and impaired psychomotor skills (patients should be warned against driving).
*   **Hangover Effect:** Residual sedation and lethargy the morning after taking longer-acting hypnotic agents.
*   **Respiratory Effects:** Can aggravate [[sleep apnea]] and cause severe respiratory depression when combined with other CNS depressants (e.g., alcohol or opioids).
*   **Dependence & Tolerance:** Prolonged use leads to receptor down-regulation, resulting in tolerance, psychological dependence, and physical dependence.
*   **Withdrawal Symptoms:** Discontinuation can precipitate rebound insomnia, severe anxiety, tremors, and potentially life-threatening [[seizures]].

### Benzodiazepine Antagonist: Flumazenil
*   **Mechanism:** Flumazenil is an imidazobenzodiazepine derivative that acts as a competitive antagonist, binding with high affinity to the benzodiazepine site on the GABAA receptor.
*   **Administration:** Given only via intravenous injection because oral administration undergoes extensive first-pass hepatic metabolism.
*   **Clinical Uses:** 
    *   Reversal of conscious sedation or general anesthesia produced by benzodiazepine administration.
    *   Management and diagnosis of suspected benzodiazepine overdose.
*   **Precautions:** The clinical duration of action is short (30 to 60 minutes); therefore, sedation may return and require repeated supplemental doses. It must be used with extreme caution as it can precipitate severe withdrawal symptoms and seizures in physically dependent patients or in cases of mixed overdose (e.g., with Antidepressant Drugs).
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
