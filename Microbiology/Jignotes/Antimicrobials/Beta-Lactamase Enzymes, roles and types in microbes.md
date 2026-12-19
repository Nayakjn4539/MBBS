---
status: pending
tags: []
subject: Microbiology
topic: Antimicrobials
up: 104
---

# Beta-Lactamase Enzymes, roles and types in microbes

### Roles of Beta-Lactamase Enzymes in Microbes

Beta-lactamase enzymes are specialized proteins produced by bacteria that serve as a primary mechanism for [[Enterococcal infections#Antimicrobial Resistance|antimicrobial resistance]] against `beta-lactam antibiotics.

- **Mechanism of Action:** They hydrolyze the `beta-lactam ring (the active structural site) of `beta-lactam antibiotics`, thereby deactivating their antibacterial properties and rendering the drugs ineffective.
- **Production:** These enzymes are produced by both `Gram-positive bacteria and `Gram-negative bacteria.
- **Genetic Mediation:** The genes encoding `beta-lactamase enzymes` are predominantly coded by `plasmids.
- **Horizontal Gene Transfer:** They are primarily transferred from one bacterium to another via [[conjugation]]. _Exception:_ In [[Staphylococcus aureus]], beta-lactamase genes are transferred via [[transduction]].

> [!warning] Diagram Alert
> Chemical structure of a beta-lactam antibiotic showing the beta-lactam ring being hydrolyzed and broken open by a beta-lactamase enzyme

### Types and Classifications of Beta-Lactamases

Beta-lactamases are categorized using two primary classification schemes:

1.  **Ambler's Classification:** A structural or molecular classification based on amino acid sequences. It divides the enzymes into four classes (A, B, C, and D).
2.  **Bush-Jacoby-Medeiros Classification:** A functional and phenotypic classification scheme. It is considered the most advanced and complex system for categorizing these enzymes.

#### Ambler's Classification (Structural/Molecular)

The Ambler system is the most commonly referenced classification in clinical microbiology. It divides `beta-lactamases into four distinct classes based on their molecular structure:

##### Class A: Extended Spectrum Beta-Lactamases (ESBL)

- **Enzyme Profile:** Organisms producing `ESBL enzymes exhibit broad resistance to multiple antibiotic classes.
- **Resistant To:** All [[penicillins]], 1st, 2nd, and 3rd generation `cephalosporins, and `monobactams.
- **Sensitive To:** `Carbapenems and `cephamycins.
- **Therapeutic Override:** Resistance **can** be overcome by utilizing a combination of a beta-lactam drug with a beta-lactamase inhibitor (e.g., [[sulbactam]] or [[clavulanic acid]]).

##### Class B: Metallo-Beta-Lactamases (MBL)

- **Enzyme Profile:** Utilizes metal ions (typically zinc) at their active site to hydrolyze the beta-lactam ring.
- **Clinical Note:** Commonly produced by highly resistant strains of [[Bacterial Classification#Gram-Negative Bacilli|Gram-negative bacilli]] like [[Escherichia coli]] and [[Pseudomonas Aeruginosa|Pseudomonas]].

##### Class C: AmpC Beta-Lactamases

- **Enzyme Profile:** Clinically significant because they are often chromosomally mediated and inducible.
- **Therapeutic Override:** Resistance **cannot** be overcome by combining a beta-lactam with standard [[beta-lactamase inhibitors]].

##### Class D: Oxacillinases

- **Enzyme Profile:** Capable of hydrolyzing `oxacillin and related anti-staphylococcal penicillins.
- **Therapeutic Override:** Resistance **can** be overcome by utilizing a beta-lactam combined with a `beta-lactamase inhibitor`.

### Summary Table: Ambler Classification of Beta-Lactamases

| Ambler Class | Primary Enzyme Type                       | Susceptible to Beta-Lactamase Inhibitors? | Key Clinical Features                                                                  |
| :----------- | :---------------------------------------- | :---------------------------------------- | :------------------------------------------------------------------------------------- |
| **Class A**  | `Extended Spectrum Beta-Lactamases (ESBL) | **Yes** (e.g., `Clavulanic acid`)         | Resistant to 1st-3rd gen `cephalosporins` & `monobactams`; Sensitive to `carbapenems`. |
| **Class B**  | `Metallo-Beta-Lactamases (MBL)            | **No** (Standard inhibitors ineffective)  | Requires zinc for activation; highly resistant.                                        |
| **Class C**  | `AmpC Beta-Lactamases                     | **No**                                    | Inducible resistance; poorly inhibited by standard inhibitors.                         |
| **Class D**  | `Oxacillinases                            | **Yes**                                   | Hydrolyzes `oxacillin`.                                                                |

> **💡 Mnemonic to remember the Ambler Classes:**
> **A**ll **E**lephants **B**ite **M**etals, **C**ats **A**ttack, **D**ogs **O**xidize.
>
> - **A** = **E**SBL
> - **B** = **M**etallo-beta-lactamases (MBL)
> - **C** = **A**mpC
> - **D** = **O**xacillinase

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
