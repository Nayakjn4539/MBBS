---
status: pending
tags: []
subject: Pharmacology
topic: Antidepressant Drugs
up: 499
---

# Sertraline

**Drug Classification:** Selective Serotonin Reuptake Inhibitor (SSRI).

#### Mechanism of Action
*   Sertraline acts by selectively inhibiting the serotonin transporter (SERT).
*   It blocks the reuptake of [[serotonin]] (5-HT) into the presynaptic neuron, which leads to increased availability of 5-HT at the [[synaptic cleft]] and enhances serotonergic transmission in the [[central nervous system]].
*   It is highly selective for SERT and has negligible effects on the norepinephrine transporter (NET).

> [!warning] Diagram Alert
> Diagram depicting a serotonergic synapse showing Sertraline blocking the presynaptic serotonin transporter (SERT), leading to the accumulation of serotonin neurotransmitters in the synaptic cleft and sustained activation of postsynaptic 5-HT receptors.

#### Pharmacokinetics
*   **Absorption & Distribution:** It is well absorbed and exhibits high plasma protein binding of 98-99%.
*   **Metabolism:** Undergoes extensive first-pass metabolism in the liver to essentially inactive metabolites, catalyzed by multiple [[cytochrome P450]] (CYP) isoforms. Compared to fluoxetine or paroxetine, it is a less potent inhibitor of CYP2D6.
*   **Half-Life:** The plasma half-life is approximately 23 to 26 hours.
*   **Clearance & Excretion:** Clearance is decreased in the elderly and in patients with [[Chronic Liver Disease|liver disease]], requiring careful dose adjustments. Only a minimal fraction (<1%) of the unchanged drug is excreted in the urine.

#### Clinical Indications
Sertraline is utilized in the management of multiple psychiatric and affective disorders:
*   **Major depressive disorder** (Endogenous depression).
*   **Obsessive-compulsive disorder** (OCD): Considered a primary drug of choice.
*   **Anxiety disorders**.
*   **Posttraumatic stress disorder** (PTSD).

#### Adverse Effects
Adverse effects are predominantly linked to excessive stimulation of peripheral and central [[Serotonin#Serotonin Receptors|serotonin receptors]]:
*   **Gastrointestinal:** Nausea, [[Epidemiology & control of acute diarrheal disease|diarrhea]], dyspepsia, and anorexia. These are partially mediated by 5-HT3 receptors in the GI tract.
*   **Sexual Dysfunction:** [[Erectile dysfunction]], delayed ejaculation, and anorgasmia.
*   **CNS/Psychiatric:** Agitation, insomnia, vivid dreams, and potentially a dullness of concentration with chronic treatment. It may also increase the risk of suicidal thoughts or behavior.
*   **Metabolic:** Weight gain.
*   **Other Risks:** Can pose risks for bleeding, mania/hypomania, and [[seizures]].

> **Mnemonic for SSRI Adverse Effects: "The 3 S's"**
> *   **S**tomach upset (Nausea, Diarrhea)
> *   **S**exual dysfunction (Anorgasmia, Erectile dysfunction)
> *   **S**timulation / **S**leeplessness (Insomnia, Agitation)

#### Drug Interactions & Toxicity
*   **Serotonin Syndrome:** Co-administration with Monoamine Oxidase Inhibitors (MAOIs) is strictly contraindicated. Combining Sertraline with MAOIs (e.g., phenelzine, selegiline) creates a life-threatening risk for serotonin syndrome (characterized by delirium, [[hyperthermia]], rigidity, and autonomic instability). 
    *   *Clinical Rule:* A washout period of at least 2 weeks is required before switching between an SSRI and an MAOI.
*   **Overdose:** Features a low risk of fatality in isolated overdose when compared to Antidepressant Drugs (TCAs), but the risk escalates significantly if combined with other serotonergic agents.

#### Clinical Dosage Summary

| Parameter | Details |
| :--- | :--- |
| **Typical Daily Dose** | 100-150 mg |
| **Dosing Frequency** | Once daily (due to long half-life), |
| **Primary Target** | Serotonin transporter (SERT) |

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
