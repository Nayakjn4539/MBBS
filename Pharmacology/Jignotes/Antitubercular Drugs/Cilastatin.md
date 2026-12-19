---
status: pending
tags: []
subject: Pharmacology
topic: Antitubercular Drugs
up: 1037
---

# Cilastatin

### Overview of Cilastatin

Cilastatin is a pharmacological agent that lacks intrinsic antibacterial activity but is universally co-administered with the beta-lactam antibiotic [[imipenem]]. In the context of [[tuberculosis]] and other severe bacterial infections, it serves a critical pharmacokinetic protective role to ensure the efficacy of imipenem.

### Mechanism of Action

When administered alone, imipenem is rapidly metabolized and inactivated in the kidneys by a specific brush-border enzyme. 
*   **Enzyme Inhibition:** Cilastatin acts as a specific, reversible inhibitor of renal dihydropeptidase (also known as dehydropeptidase-I) located in the proximal renal tubules.
*   **Pharmacokinetic Enhancement:** By inhibiting this enzyme, cilastatin prevents the renal degradation of imipenem, thereby increasing its half-life, maintaining high therapeutic concentrations of the active drug in the urinary tract and systemic circulation, and preventing the formation of potentially nephrotoxic metabolites.

> [!warning] Diagram Alert
> Flowchart demonstrating the degradation of imipenem by renal dihydropeptidase in the proximal tubule and the site of enzymatic blockade by cilastatin

### Role in the Treatment of Tuberculosis

While not a first-line agent, the imipenem/cilastatin combination has a designated place in the management of resistant forms of tuberculosis, specifically multidrug-resistant tuberculosis ([[National Tuberculosis Elimination Program\|MDR-TB]]) and extensively drug-resistant tuberculosis ([[National Tuberculosis Elimination Program|XDR-TB]]). 

*   **WHO Classification:** Under the World Health Organization (WHO) guidelines for MDR-TB treatment, beta-lactam antibiotics (including carbapenems like imipenem/cilastatin) are classified as **Group C drugs**. 
*   **Clinical Usage:** They are utilized as add-on or reserve agents when a sufficient treatment regimen cannot be constructed using core Group A drugs and Group B drugs due to extensive resistance patterns or drug intolerance.
*   **Historical/Alternative Classification:** In various national and pharmacological guidelines, imipenem/cilastatin has historically been categorized under "drugs with doubtful/unproven efficacy" against *[[Mycobacterium tuberculosis]]*, placing it strictly as a salvage therapy rather than a routine option.

### Pharmacological Profile of Imipenem/Cilastatin

| Feature | Description |
| :--- | :--- |
| **Drug Class** | Carbapenems (a subclass of beta-lactam antibiotics) |
| **Antimicrobial Spectrum** | Extremely broad-spectrum; covers gram-positive bacteria, gram-negative bacteria, and anaerobic organisms |
| **Role of Imipenem** | Binds to penicillin-binding proteins to inhibit bacterial cell wall synthesis, leading to cell death |
| **Role of Cilastatin** | Inhibits renal dihydropeptidase to decrease imipenem metabolism |

### Adverse Effects

The adverse effect profile of the imipenem/cilastatin combination is primarily driven by the imipenem component. 
1.  **Central Nervous System Toxicity:** The most significant and high-yield adverse effect of imipenem is its propensity to lower the seizure threshold, causing **[[seizures]]**. This is especially prominent in patients with underlying central nervous system pathology or renal impairment if the dose is not properly adjusted.
2.  **Gastrointestinal Effects:** Nausea, vomiting, and [[Epidemiology & control of acute diarrheal disease|diarrhea]] are common.
3.  **Hypersensitivity Reactions:** Rashes and potential cross-reactivity in patients with severe penicillin allergies.

***

*Mnemonic:* 
**"Cilastatin makes Imipenem Last-atin"** 
*(Cilastatin inhibits renal dihydropeptidase, ensuring that Imipenem "lasts" longer in the body without being degraded).*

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
