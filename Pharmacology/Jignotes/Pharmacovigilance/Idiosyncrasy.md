---
status: pending
tags: []
subject: Pharmacology
topic: Pharmacovigilance
up: 53
---

# Idiosyncrasy

### Concept and Characteristics of Idiosyncrasy
*   **Definition**: Idiosyncrasy refers to uncommon, unexpected, and qualitatively abnormal [[Tricyclic Antidepressants - Predominantly NA reuptake Inhibitors#Adverse Drug Reactions|adverse drug reactions]] that occur in a specific subset of individuals.
*   **Distinction from Type A Reactions**: While Type A (augmented) adverse drug reactions are predictable from a drug's known pharmacological or toxicological profile and are generally dose-dependent, idiosyncratic reactions do not follow these expected, dose-dependent patterns.
*   **Underlying Basis**: These unpredictable reactions are frequently rooted in individual genetic differences (pharmacogenetic conditions) or distinct immunological hypersensitivities.

### Detection through Pharmacovigilance
*   **Limitations of Early Trials**: Because idiosyncratic reactions are rare and unpredictable, they are often not detected during the early stages of clinical trials that involve limited numbers of test subjects.
*   **Phase IV Clinical Trials**: Also known as postmarketing surveillance, this phase involves monitoring patients who are treated with the drug in the normal course of medical practice, which provides a much larger and more diverse study population.
*   **Role in Safety**: It is precisely during this postmarketing phase that uncommon, idiosyncratic, and long-term [[Oral Contraceptive Pills#Adverse Effects|adverse effects]] are primarily discovered. Pharmacovigilance databases and software programs, such as Vigiflow and Vigibase, are essential tools for gathering and analyzing these reports to ensure ongoing drug safety.

> [!warning] Diagram Alert
> Flowchart illustrating the pathway of a new drug entering Phase IV postmarketing surveillance, highlighting how real-world data collection across large populations leads to the discovery of rare, idiosyncratic adverse drug reactions

### Notable Clinical Examples of Idiosyncrasy

| Drug | Type of Idiosyncratic Reaction | Key Clinical Manifestations | Prevention / Management |
| :--- | :--- | :--- | :--- |
| **[[Carbamazepine]]** | Dermatological | Skin rash, [[erythema multiforme]], [[Stevens-Johnson syndrome]]. | Slow dosage titration reduces the risk. |
| **[[Pyrazinamide]]** | Hepatic | Hepatotoxicity, [[jaundice]], and rarely fatal hepatic necrosis. | Assess hepatic function before and during therapy; discontinue immediately if damage occurs. |

### Genetically-Linked Idiosyncratic Responses
Many reactions historically labeled as "idiosyncratic" are now understood to be genetically determined variants (pharmacogenetic conditions) that lead to severe adverse drug reactions.
*   **[[Glucose-6-Phosphate dehydrogenase Deficiency|G6PD Deficiency]]**: An enzyme deficiency that leads to severe, unpredictable hemolysis when the patient is exposed to certain oxidative drugs. Offending medications include [[primaquine]], [[sulfonamides]], [[dapsone]], [[nitrofurantoin]], and methylene blue.
*   **[[Malignant Hyperthermia]]**: A life-threatening hypermetabolic reaction triggered in genetically susceptible individuals by specific anesthetic agents, such as succinylcholine and [[halothane]].

### Easy to Remember Mnemonic
To remember the key features of an idiosyncratic reaction, use the mnemonic **"UNPREDICT"**:
*   **U** - **U**ncommon and **U**nexpected
*   **N** - **N**ot dose-dependent (unlike Type A reactions)
*   **P** - **P**hase IV (detected during postmarketing surveillance)
*   **R** - **R**arely seen in early clinical trials
*   **E** - **E**rythema multiforme and SJS (classic examples with carbamazepine)
*   **D** - **D**iscovered via pharmacovigilance
*   **I** - **I**ndividual genetic susceptibility (e.g., G6PD deficiency)
*   **C** - **C**arries high risk of severe toxicity (e.g., hepatotoxicity with pyrazinamide)
*   **T** - **T**argets unpredictable pathways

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
