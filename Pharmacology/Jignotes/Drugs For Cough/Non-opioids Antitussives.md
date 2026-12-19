---
status: pending
tags: []
subject: Pharmacology
topic: Drugs For Cough
up: 207
---
# Non-opioids Antitussives

### Central Non-Opioid Antitussives

Central cough suppressants act by inhibiting the cough center located in the medulla oblongata. They elevate the threshold for coughing and are primarily used for symptomatic relief of dry, non-productive cough. 

#### 1. Dextromethorphan
*   **Chemistry:** It is the D-isomer of the morphinan derivative (d-3-methoxy-N-methylmorphinan).
*   **Mechanism of Action:** Acts centrally to elevate the threshold for coughing. It acts as an NMDA receptor antagonist and does *not* bind to mu-opioid receptors.
*   **Efficacy:** Its antitussive potency is nearly equal to that of codeine but produces fewer subjective and gastrointestinal side effects. Unlike opioids, it does not inhibit ciliary activity in the airways.
*   **Dosage:** Typically 10 to 20 mg every 4 hours or 30 mg every 6 to 8 hours (maximum 120 mg/day).
*   **Adverse Effects:** Generally has a low toxicity profile at therapeutic doses. It does not cause [[constipation]] or addiction.
*   **Toxicity & Interactions:** 
    *   It inhibits neuronal serotonin uptake. Co-administration with MAO inhibitors is strictly contraindicated as it can precipitate a fatal serotonin syndrome.
    *   At extremely high doses, its NMDA receptor antagonism can cause hallucinations, euphoria, perceptual distortions, and dissociative states, leading to its abuse potential.

#### 2. Noscapine
*   **Chemistry:** A naturally occurring opium alkaloid.
*   **Mechanism of Action:** Potent central antitussive without any significant CNS effects in therapeutic doses. It completely lacks the typical disadvantages of opioids (no analgesia, no respiratory depression, no addiction liability, and no constipation).
*   **Dosage:** 15 to 30 mg every 6 hours.
*   **Adverse Effects:** Occasional nausea. Large doses can induce histamine release, which may lead to bronchoconstriction. Therefore, it should be used cautiously in patients with [[bronchial asthma]].

#### 3. Pholcodine
*   **Chemistry:** A synthetic derivative of morphine.
*   **Mechanism of Action:** Despite being structurally related to codeine, it lacks significant activity at [[opioid receptors]] and has no analgesic or addictive properties. 
*   **Features:** It is at least as effective as codeine as an antitussive, has a long half-life (allowing for once or twice daily dosing), and does not cause constipation.

---

### Peripherally Acting Non-Opioid Antitussives

#### 1. Benzonatate
*   **Chemistry:** Chemically related to the local anesthetic procaine.
*   **Mechanism of Action:** Acts peripherally by anesthetizing stretch receptors located in the respiratory passages, [[Anantomical development of lungs|lungs]], and pleura. By dampening the activity of these receptors, it reduces the cough reflex. It also possesses some central antitussive effects.
*   **Dosage:** 100 mg three times per day (up to 600 mg/day).
*   **Adverse Effects:** Can cause severe allergic reactions in patients who are hypersensitive to para-aminobenzoic acid (PABA), which is a metabolite of benzonatate.

---

### Adjuvant Agents: Antihistamines

While not primary antitussives, certain first-generation H1 antihistamines are commonly used in cough mixtures.
*   **Mechanism of Action:** Provide symptomatic relief largely through their anticholinergic activity (which dries up secretions) and sedative properties (which suppress the urge to cough). They are particularly useful for coughs driven by postnasal drip or [[allergic rhinitis]].
*   **Caution:** By drying respiratory secretions, they can thicken the sputum, making it harder to expectorate. Therefore, they should be avoided in conditions with productive coughs or bronchial asthma.
*   **Common Examples:** [[Diphenhydramine]], Chlorpheniramine, [[Promethazine]].

---

### Summary of Non-Opioid Antitussives

| Drug | Site of Action | Key Features & Advantages | Important Adverse Effects/Precautions |
| :--- | :--- | :--- | :--- |
| **Dextromethorphan** | Central (Medulla) | NMDA antagonist; no ciliary inhibition; equal potency to codeine | Risk of serotonin syndrome with MAO inhibitors; hallucinations at high doses |
| **Noscapine** | Central (Medulla) | Lacks opioid side effects; no constipation | May cause histamine release (avoid in asthmatics) |
| **Pholcodine** | Central (Medulla) | Long acting; no addiction liability | Minimal side effects |
| **Benzonatate** | Peripheral (Stretch receptors) | Anesthetizes respiratory stretch receptors | Allergy in patients sensitive to PABA |
| **Diphenhydramine** | Central & Peripheral | Sedative and anticholinergic | Thickens sputum (avoid in productive cough) |

> [!warning] Diagram Alert
> A flowchart showing the sites of action of non-opioid antitussives: central pathways (targeting the medullary cough center for dextromethorphan, noscapine, pholcodine) vs. peripheral pathways (targeting lung stretch receptors for benzonatate)

---
**ðŸ’¡ Fun Mnemonic to remember the 4 main non-opioid antitussives!**
**D**umb **N**injas **P**unch **B**ricks!
*   **D** = Dextromethorphan
*   **N** = Noscapine
*   **P** = Pholcodine
*   **B** = Benzonatate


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
