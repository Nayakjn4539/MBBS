---
status: pending
tags: []
subject: Pharmacology
topic: Macrolide And Others
up: 1007
---

# Fosfomycin

### Overview and Mechanism of Action
Fosfomycin is a bactericidal cell wall synthesis inhibitor structurally distinct from other classes of antibiotics like beta-lactams. 

*   **Chemical Nature:** It is a structural analog of phosphoenolpyruvate (PEP).
*   **Target Enzyme:** It acts by irreversibly inhibiting the cytosolic enzyme enolpyruvate transferase (also known as MurA).
*   **Result:** This inhibition prevents the transfer of the enolpyruvate moiety to UDP-N-acetylglucosamine, thereby blocking the very first committed step of bacterial peptidoglycan synthesis.

> [!warning] Diagram Alert
> flowchart showing the mechanism of action of fosfomycin inhibiting enolpyruvate transferase in the bacterial cell wall synthesis pathway

### Spectrum of Activity and Pharmacokinetics
*   **Antimicrobial Spectrum:** It is highly effective against a variety of Gram-negative bacteria.
*   **Pharmacokinetics:** The drug is heavily concentrated in the urine, making it an excellent choice for urological infections.

### Clinical Uses and Dosing
Due to its unique concentration properties, the clinical application of Fosfomycin is highly specialized:
*   **Primary Indication:** Treatment of acute uncomplicated cystitis and other lower [[Treatment of Urinary Tract Infections|urinary tract infections]].
*   **Dosage:** It is uniquely administered as a **3 gram single dose**.

### Special Populations
*   **Pregnancy:** Fosfomycin is considered **safe in pregnancy**, making it a valuable option for treating urinary tract infections in pregnant women where other antibiotic choices might be restricted.

### Summary Profile

| Feature | Characteristic |
| :--- | :--- |
| **Drug Class** | Cell wall synthesis inhibitor |
| **Mechanism** | Inhibits enolpyruvate transferase by acting as a phosphoenolpyruvate analog |
| **Key Target Organisms**| Gram-negative bacteria |
| **Site of Concentration**| Urine |
| **Standard Regimen** | 3 g single oral dose |
| **Pregnancy Safety** | Safe |

> **Mnemonic: FOS-FO-mycin**
> **F**or **O**ne **S**hot (3 gram single dose)
> **F**or **O**bsterics (Safe in pregnancy)
> **My** **C**ystitis **I**s **N**uked (Used for UTIs, concentrates in urine)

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
