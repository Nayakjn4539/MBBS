---
status: pending
tags: []
subject: Pharmacology
topic: Beta-Lactam Antibiotics
up: 953
---

# Mezlocillin

#### Classification and Overview
*   **Drug Class:** Beta-lactam antibiotics
*   **Subclass:** [[Penicillins]] ➔ Extended-spectrum penicillins ➔ Ureidopenicillins.
*   **Chemical Characteristic:** Molecules in the ureidopenicillins subclass uniquely possess both positive (+ve) and negative (-ve) charges.
*   **Physical Property:** This dual charge structure confers maximum water solubility among the penicillin classes.

#### Mechanism of Action
*   Like all beta-lactam antibiotics, mezlocillin is a bactericidal agent that targets the bacterial cell envelope.
*   It exerts its effect by binding to specific penicillin-binding proteins (PBPs) located on the bacterial cell membrane.
*   This binding critically disrupts bacterial cell wall synthesis and cross-linking, ultimately leading to osmotic instability, lysis, and death of the susceptible microorganisms.

#### Antimicrobial Spectrum
*   Mezlocillin is an extended-spectrum penicillin specifically developed to broaden the antimicrobial reach beyond that of standard [[aminopenicillins]].
*   **Gram-Negative Efficacy:** The primary clinical advantage of mezlocillin and other ureidopenicillins is that they are most effective against Gram-negative bacteria. 

#### Pharmacokinetics and Administration
*   **Route of Administration:** Mezlocillin is generally administered via the parenteral route (such as an intravenous infusion or intramuscular injection) to achieve rapid, high systemic concentrations for serious Gram-negative infections.
*   It is frequently used in hospital settings where broad-spectrum, aggressive antibacterial therapy is warranted.

#### The Ureidopenicillin Family

| Feature | Details |
| :--- | :--- |
| **Subclass Category** | Ureidopenicillins |
| **Key Drugs** | Mezlocillin, Azlocillin, [[Piperacillin]] |
| **Key Chemical Trait** | Contain both +ve and -ve charges |
| **Solubility** | Maximum water solubility |
| **Primary Target Organisms** | Gram-negative bacteria |

#### Mnemonic for Ureidopenicillins
**MAP** your way to effectively fighting Gram-negative bugs!
*   **M** - Mezlocillin
*   **A** - Azlocillin
*   **P** - Piperacillin

> [!warning] Diagram Alert
> Flowchart showing the classification of Penicillins branching down from cell wall synthesis inhibitors to Extended-Spectrum Penicillins, then to the Ureidopenicillins subclass, highlighting the MAP drugs (Mezlocillin, Azlocillin, Piperacillin) alongside their hallmark traits of positive/negative charges and maximum water solubility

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
