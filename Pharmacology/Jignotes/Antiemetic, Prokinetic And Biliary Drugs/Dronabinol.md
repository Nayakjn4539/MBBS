---
status: pending
tags: []
subject: Pharmacology
topic: Antiemetic, Prokinetic And Biliary Drugs
up: 821
---

# Dronabinol

### Overview of Dronabinol
Dronabinol is a pure, synthetically produced or extracted form of Î”-9-tetrahydrocannabinol (THC), which is the primary active pharmacological principle of the Cannabis sativa plant. It belongs to the class of cannabinoids and is primarily utilized in medical pharmacology as an antiemetic agent and an appetite stimulant.

### Mechanism of Action
The antiemetic and appetite-stimulating effects of dronabinol are mediated through the endocannabinoid system. 
*   **Target Receptor:** It acts as an agonist primarily at the CB1 cannabinoid receptors.
*   **Site of Action:** These receptors are densely located on neurons in and around the chemoreceptor trigger zone (CTZ) in the area postrema and the medullary vomiting center of the brainstem.
*   **Effect:** Activation of the CB1 cannabinoid receptors dampens the excitability of these neurons, thereby suppressing the emetic reflex and reducing nausea.

> [!warning] Diagram Alert
> flowchart showing the activation of CB1 receptors in the CTZ leading to the inhibition of the emetic reflex in the medullary vomiting center

### Therapeutic Uses
Despite its efficacy, dronabinol is generally reserved for specific clinical scenarios due to its prominent [[central nervous system]] effects. 
1.  **Chemotherapy-induced nausea and vomiting (CINV):** Used as an alternative or adjuvant antiemetic for moderately emetogenic chemotherapy in patients who cannot tolerate or are unresponsive to first-line antiemetics (like [[5-HT3 Antagonists as Antiemetic-Prokinetics#5-HT3 Receptor Antagonists|5-HT3 receptor antagonists]]). Its efficacy can be enhanced when co-administered with [[dexamethasone]].
2.  **Anorexia and Cachexia:** Prescribed for appetite stimulation and to manage weight loss specifically associated with [[HIV  AIDS|HIV infection]] and [[AIDS]].

### Pharmacokinetics (ADME)
The pharmacokinetic profile of dronabinol is highly influenced by its lipophilic nature.

| Pharmacokinetic Phase | Characteristics |
| :--- | :--- |
| **Absorption** | Highly lipid-soluble; readily absorbed after oral administration. Onset of action is within 1 hour, reaching peak plasma levels in 2 to 4 hours. Undergoes extensive first-pass metabolism, leading to low systemic bioavailability (only 10%-20%). |
| **Distribution** | Extremely high protein binding (>95%). Has a very large [[volume of distribution]], meaning it accumulates in lipid-rich tissues. |
| **Metabolism** | Extensively metabolized in the liver. The principal active metabolite is 11-OH-delta-9-tetrahydrocannabinol. |
| **Excretion** | Eliminated primarily via the biliary-fecal route (85%), with a minor fraction (10%-15%) excreted in the urine. Due to lipid sequestration and a long half-life, metabolites can remain detectable in the body for several weeks following a single dose. |

### Adverse Effects & Toxicity
Because dronabinol is essentially pure THC, its side effect profile heavily mirrors marijuana intoxication. 

*   **Central Nervous System Effects:** Produces "marijuana-like highs." Symptoms include euphoria, somnolence, detachment, dizziness, anxiety, nervousness, and panic. In susceptible individuals, it can trigger disturbing paranoid reactions and abnormalities in thinking.
*   **Cardiovascular Effects:** Exerts prominent central sympathomimetic activity. This presents as palpitations, [[tachycardia]], vasodilation, and [[Postural Hypotension|hypotension]].
*   **Ocular Effects:** Commonly causes conjunctival injection (bloodshot eyes).
*   **Abstinence syndrome:** Abrupt withdrawal after prolonged use can lead to irritability, insomnia, and restlessness. 

**Mnemonic for Dronabinol Side Effects:** Remember the word **WEED**
*   **W** - **W**ithdrawal symptoms upon abrupt cessation (irritability, insomnia)
*   **E** - **E**uphoria & Encephalopathy-like CNS effects (paranoia, somnolence, panic)
*   **E** - **E**yes become bloodshot (conjunctival injection)
*   **D** - **D**rops blood pressure (hypotension) & causes Dysrhythmias (tachycardia)

### Drug Interactions & Clinical Precautions
*   **Protein Displacement:** Due to its high affinity for [[plasma proteins]] (>95% bound), dronabinol can displace other highly protein-bound drugs, potentially increasing their free plasma concentrations and risk of toxicity. Dosages of concurrent medications may need adjustment.
*   **Substance Abuse:** It possesses a high abuse liability. It must be prescribed with extreme caution in patients with a history of substance abuse, alcoholism, or psychiatric disorders.
*   **Dosing Strategy:** To mitigate daytime perception of the adverse CNS effects, clinicians often recommend evening dosing or slow upward dose titration.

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
