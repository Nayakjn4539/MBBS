---
status: pending
tags: []
subject: Pharmacology
topic: Opioids
up: 538
---

# Pethidine

### Overview of Pethidine

Pethidine, also universally known as meperidine, is a potent synthetic opioid used primarily for the management of moderate to severe pain. It belongs to the phenylpiperidine chemical class of [[opioid analgesics]]. 

### Mechanism of Action
*   Pethidine exerts its primary pharmacological effects by binding to and acting as a full agonist at the mu-opioid receptors within the [[central nervous system]]. 
*   By mimicking endogenous peptide neurotransmitters like endorphins and enkephalins, it modifies the perception of and reaction to pain.

### Pharmacokinetics (ADME)
*   **Absorption:** Pethidine is readily absorbed through all routes of administration. After oral ingestion, only about 50% of the drug escapes first-pass metabolism to enter the systemic circulation. 
*   **Distribution:** Peak plasma concentrations are achieved within 45 minutes to 2 hours, depending on the route of administration.
*   **Metabolism:** The drug is chiefly metabolized in the liver with an elimination half-life of approximately 3 hours. It undergoes N-demethylation mediated by [[cytochrome P450]] enzymes to form normeperidine, an active and potentially toxic metabolite. It can also be hydrolyzed into meperidinate. 
*   **Special Populations:** In patients with [[Primary Biliary Cirrhosis|liver cirrhosis]], the bioavailability of pethidine can increase up to 80%, and the half-lives of both the parent drug and normeperidine are significantly prolonged.

> [!warning] Diagram Alert
> Flowchart illustrating the hepatic metabolism of pethidine into its active metabolite normeperidine via N-demethylation, and its subsequent renal excretion

### Pharmacological Actions
#### 1. Central Nervous System (CNS)
*   Produces strong [[analgesia]], [[sedation]], and respiratory depression. 
*   Unlike many other opioids, it possesses local anesthetic properties, which is especially notable when administered via the epidural route.
*   **CNS Excitation:** High doses or drug accumulation can lead to paradoxical CNS excitation, characterized by muscle twitches, tremors, and [[seizures]]. This effect is largely attributed to the accumulation of its metabolite, normeperidine.

#### 2. Cardiovascular System
*   While intramuscular administration does not significantly affect heart rate, intravenous administration frequently causes a marked increase in heart rate ([[tachycardia]]). 
*   It acts as a strong releaser of [[histamine]], which can contribute to its cardiovascular effects.

#### 3. Gastrointestinal Tract
*   Pethidine causes significantly less [[constipation]] compared to [[morphine]], even when given over prolonged periods. 
*   Like other opioids, it slows [[gastric emptying]], which can delay the absorption of concurrently administered drugs.

#### 4. Uterus and Labor
*   The drug mildly stimulates the uterine muscles in nonpregnant women. 
*   When administered during active labor, it does not delay the birth process; rather, it may increase the amplitude, duration, and frequency of uterine contractions. 

### Therapeutic Uses
*   **Analgesia:** Used for the relief of moderate to severe pain, typically having an effective duration of 1.5 to 3 hours. Approximately 75 to 100 mg of parenteral pethidine is equianalgesic to 10 mg of morphine. 
*   **Obstetrics:** Extensively used for obstetric analgesia due to its favorable profile on uterine contractions and labor progression.

### Adverse Effects and Contraindications
*   **Neurotoxicity:** The accumulation of normeperidine has potent CNS stimulant properties, leading to seizures and tremors. 
*   **Renal Failure:** Because normeperidine is excreted renally, it can easily accumulate to toxic levels in patients with compromised kidney function. Therefore, pethidine is contraindicated in patients with [[Acute renal failure|renal failure]].
*   **Intracranial Pressure:** By depressing respiration, pethidine causes an accumulation of carbon dioxide, resulting in cerebrovascular dilation, increased cerebral blood flow, and a dangerous elevation in cerebrospinal fluid pressure.

### Drug Interactions
*   **Monoamine Oxidase Inhibitors (MAOIs):** Pethidine is strictly contraindicated for concurrent use with MAO inhibitors. Most of the drug is inactivated by MAO-A; when this enzyme is inhibited, a massive shift occurs toward the alternative metabolic pathway, generating excessive amounts of the CNS-stimulating normeperidine and massively increasing the risk of seizures and fatal reactions.

### Comparison Table: Pethidine vs. Morphine

| Feature | Pethidine (Meperidine) | Morphine |
| :--- | :--- | :--- |
| **Class** | Phenylpiperidine derivative | Natural phenanthrene alkaloid |
| **Equianalgesic Dose (IM)** | 75 - 100 mg | 10 mg |
| **Constipation** | Mild to minimal | Severe |
| **Heart Rate Effect** | Can cause tachycardia (especially IV) | Generally causes [[bradycardia]] (vagal stimulation) |
| **Active Metabolites** | Normeperidine (causes CNS excitation) | Morphine-6-glucuronide (causes analgesia) |
| **Use in Renal Failure** | Contraindicated (due to metabolite toxicity) | Used with extreme caution |
| **Obstetric Analgesia** | Frequently preferred | Less commonly preferred |

### Mnemonic for Pethidine
To remember the unique characteristics of Pethidine, remember the word **PETH**:
*   **P** - Phenylpiperidine class
*   **E** - **E**xcitation of CNS (due to normeperidine causing seizures)
*   **T** - **T**achycardia (upon IV administration)
*   **H** - **H**istamine release (prominent)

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
