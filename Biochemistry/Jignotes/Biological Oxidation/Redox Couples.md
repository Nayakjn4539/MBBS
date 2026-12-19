---
status: pending
tags: []
subject: Biochemistry
topic: Biological Oxidation
up: 247
---

# Redox Couples

### Redox Couples and Biological Oxidation

A **redox couple** (or **redox pair**) is defined as a pair of compounds that exists in both an oxidized state and a reduced state participating in a half-reaction. In biological oxidation, energy is derived by the transfer of electrons from one redox couple to another.

*   **Oxidation**: The loss of electrons.
*   **Reduction**: The gain of electrons.
*   Whenever a molecule acts as an electron donor (gets oxidized), another molecule must act as an electron acceptor (gets reduced). For example, the oxidation of [[NADH]] to NAD+ is coupled with the reduction of FMN to FMNH2.

#### Standard Redox Potential ($E_0$)
*   The **redox potential** ($E_0$) is a quantitative measure of the tendency of a redox pair to lose or gain electrons.
*   These specific standard potentials are typically assigned at a standard physiological state: **pH 7.0 and 25Â°C**.
*   **Direction of Electron Flow**: Electrons are *always* transferred in the **ascending order of redox potential** (from a more negative value to a more positive value).
*   A redox pair with a highly negative redox potential has a high tendency to donate electrons (strong reducing agent), while a pair with a highly positive redox potential has a high tendency to accept electrons (strong oxidizing agent).

#### Common Redox Couples and Their Standard Redox Potentials
The components of the **[[electron transport chain]]** (ETC) are arranged strictly in ascending order of their redox potential.

| Redox Couple | Standard Redox Potential ($E_0$ in Volts) |
| :--- | :--- |
| **H+/H2** | -0.42 V |
| **NADP+/NADPH** | -0.34 V |
| **NAD+/NADH** | -0.32 V |
| **NADH Dehydrogenase (FMN/FMNH2)** | -0.30 V |
| **Lipoate** | -0.29 V |
| **Acetoacetate/Î²-Hydroxybutyrate** | -0.27 V |
| **FAD/FADH2** | -0.219 V |
| **[[Pyruvate]]/Lactate** | -0.19 V |
| **[[Oxaloacetate]]/Malate** | -0.19 V |
| **Fumarate/Succinate** | +0.03 V |
| **Cytochrome b ($Fe^{3+}$/$Fe^{2+}$)** | +0.08 V |
| **[[Ubiquinone]] ([[Coenzyme Q]])** | +0.10 V |
| **Cytochrome c1 ($Fe^{3+}$/$Fe^{2+}$)** | +0.22 V |
| **[[Cytochrome c]] ($Fe^{3+}$/$Fe^{2+}$)** | +0.25 V |
| **Cytochrome a ($Fe^{3+}$/$Fe^{2+}$)** | +0.29 V |
| **Oxygen/Water** | +0.82 V |

> [!warning] Diagram Alert
> A staircase or cascading flowchart showing electrons falling from the highly negative NAD+/NADH couple down through the progressively more positive cytochromes, ultimately landing on the Oxygen/Water redox couple at the bottom

#### Significance in the Electron Transport Chain (ETC)
*   The primary principle of the electron transport chain relies entirely on the properties of these redox couples.
*   Because NADH has a highly negative potential (-0.32 V), it readily donates its electrons.
*   Because molecular oxygen has the most positive potential (+0.82 V), it serves as the **final electron acceptor** in cellular respiration.
*   The free energy released as electrons "fall" down this potential gradient is harnessed to pump protons and synthesize [[Adenosine Triphosphate|ATP]] via [[Oxidative Phosphorylation\|oxidative phosphorylation]].

#### Mnemonic for the Flow of Electrons in the ETC
To remember the general sequence of electron carriers based on their ascending redox potential:
**N**ever **F**orget **Q**ueen **B**eatrice's **C**rown **A**lways **O**utshines!
*   **N** = NAD+
*   **F** = FMN / FAD
*   **Q** = Coenzyme Q (Ubiquinone)
*   **B** = Cytochrome b
*   **C** = Cytochrome c1 & Cytochrome c
*   **A** = Cytochrome a & Cytochrome a3
*   **O** = Oxygen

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
