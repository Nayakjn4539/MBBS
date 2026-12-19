---
status: pending
tags: []
subject: Pharmacology
topic: Cvs-Antiarrythmic Drugs
up: 595
---

# Procainamide

Procainamide is a Class IA antiarrhythmic drug used primarily in the management of specific [[cardiac arrhythmias]]. 

#### Mechanism of Action
*   **Ion Channel Blockade:** Procainamide acts by limiting the conductance of sodium ions (and potassium ions) across the [[cell membrane]], exhibiting a local anaesthetic action. It selectively binds to and blocks voltage-gated sodium channels predominantly in their open state. 
*   **Use-Dependent Blockade:** The blockade is "use-dependent," meaning it blocks more effectively in rapidly firing fibers because greater numbers of [[Ion channels and pores|sodium channels]] are in the activated/inactivated state. The recovery from the drug-induced block takes 1 to 10 seconds.
*   **Cardiac Action Potential Effects:** It produces a moderate delay in cellular depolarization and a maximum delay in cellular repolarization. It also reduces the rate of phase-4 depolarization in automatic cells. 
*   **ECG Changes:** These cellular effects manifest on an electrocardiogram as a widened QRS complex and a prolonged [[QT interval]].

> [!warning] Diagram Alert
> Cardiac action potential curve showing phase 0 depolarization delay and phase 3 repolarization prolongation by Class IA antiarrhythmics

#### Pharmacokinetics and Metabolism
*   **Administration:** Can be administered via the oral route or the intravenous route. 
*   **Dosage:** Oral dosing typically starts with 0.5–1 g followed by 0.25–0.5 g every 2 hours, with a maintenance dose of 0.5 g every 4–6 hours. Formulations that allow slow release into the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]] are available.
*   **Metabolism:** It is heavily metabolized in the liver via acetylation.
*   **Genetic Polymorphism:** The rate of metabolism depends on the NAT2 gene, which divides the population into fast acetylators and slow acetylators. 

#### Clinical Indications
*   **Ventricular Arrhythmias:** Highly effective in the treatment of ventricular tachycardia.
*   **Arrhythmia Suppression:** Considered for maintaining the suppression of cardiac arrhythmias, though limited by its adverse effect profile.

#### Adverse Effects
The clinical utility of procainamide is often limited by its side effect profile, especially with long-term use.
*   **Autoimmune:** Can induce a reversible systemic lupus syndrome (drug-induced lupus), which is much more common in slow acetylators. This may present with pleuritis and [[pericarditis]].
*   **Cardiovascular:** Higher doses can lead to [[Postural Hypotension|hypotension]], heart block, and severe [[Ventricular Arrythmias#Ventricular Arrhythmias|ventricular arrhythmias]] such as Torsades de pointes. 
*   **Gastrointestinal & Systemic:** Commonly causes nausea, vomiting, flushing, and various [[Hypersensitivity#Hypersensitivity Reactions|hypersensitivity reactions]]. 

| System | Specific Adverse Effects |
| :--- | :--- |
| **Cardiovascular** | Hypotension, heart block, Torsades de pointes, flushing |
| **Autoimmune/Rheumatologic** | Systemic lupus syndrome, pleuritis, pericarditis |
| **Gastrointestinal** | Nausea, vomiting |
| **Immunologic** | Hypersensitivity reactions |

#### Mnemonic for Procainamide Side Effects
Remember the word **PROCAIN**:
*   **P**leuritis & **P**ericarditis
*   **R**eversible lupus syndrome
*   **O**pen-state sodium channel blocker
*   **C**ardiac block & conduction delays
*   **A**cetylation dictates toxicity (Slow acetylators at higher risk)
*   **I**ntravenous or Oral administration
*   **N**ausea & Vomiting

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
