---
status: pending
tags: []
subject: Biochemistry
topic: Biological Oxidation
up: 246
---
# Redox potentials

### Basics of Biological Oxidation and Redox Potentials

Understanding **Biological oxidation** requires a firm grasp of electron transfer. In living systems, energy is derived from the controlled reaction of hydrogen with oxygen to form water, utilizing specific enzymes and electron carriers.

*   **Oxidation**: The *loss* of electrons (or hydrogen) from a molecule.
*   **Reduction**: The *gain* of electrons (or hydrogen) by a molecule.

> **Mnemonic for Oxidation and Reduction:** 
> **OIL RIG** - **O**xidation **I**s **L**oss, **R**eduction **I**s **G**ain (of electrons).
> *Alternatively:* **LEO** the lion says **GER** - **L**ose **E**lectrons **O**xidation, **G**ain **E**lectrons **R**eduction.

#### The Redox Couple
A **Redox couple** (or **redox pair**) consists of a compound that can exist in both a reduced state and an oxidized state (e.g., **NAD+** / **[[NADH]]** or **FAD** / **FADH2**). In any redox reaction, the oxidation of one molecule (the electron donor) is always accompanied by the reduction of a second molecule (the electron acceptor). 

---

### Standard Redox Potential ($E_0$)

**Redox potential** ($E_0$), also known as **oxidation-reduction potential**, is a quantitative measure of the tendency of a **redox couple** to either lose or gain electrons. It is expressed in volts and is determined under standard conditions (pH 7.0 and 25Â°C).

**Key Principles of Redox Potential:**
1. **Negative Redox Potential ($E_0$)**: Indicates a strong reducing agent or **reductant**. These compounds have a strong tendency to *lose* electrons (donate them).
2. **Positive Redox Potential ($E_0$)**: Indicates a strong oxidizing agent or **oxidant**. These compounds have a strong tendency to *accept* electrons.
3. **Direction of Electron Flow**: Electrons always flow spontaneously from a **redox couple** with a more negative $E_0$ to a **redox couple** with a more positive $E_0$.

> [!warning] Diagram Alert
> electron flow through the electron transport chain showing ascending redox potentials from nadh to molecular oxygen

---

### Relationship Between Redox Potential and Free Energy

The change in standard redox potential ($\Delta E_0$) is directly and mathematically related to the change in **Standard Free Energy** ($\Delta G^\circ$). 
*   When electrons flow from a highly negative potential to a highly positive potential, energy is released (an **exergonic reaction**).
*   In biological systems, this released energy is captured to drive **ATP synthesis** through a process called **[[Oxidative phosphorylation]]**.

---

### Redox Potentials of Important Biological Couples

The following table lists the redox potentials of key biological molecules, arranged in ascending order (from most negative to most positive). This sequence dictates the precise flow of electrons down the **[[Electron Transport Chain]]** (**ETC**).

| Redox Couple (Oxidized/Reduced) | Standard Redox Potential ($E_0$ in Volts) | Biological Role / Location |
| :--- | :--- | :--- |
| **H+** / **H2** | -0.42 | Reference Standard |
| **NADP+** / **[[NADPH]]** | -0.34 | Reductive Biosynthesis |
| **NAD+** / **NADH** | -0.32 | Major electron carrier to **[[Complex I]]** |
| **NADH Dehydrogenase** (**FMN** / **FMNH2**) | -0.30 | Acceptor in **Complex I** |
| **Lipoate** | -0.29 | Coenzyme in **Pyruvate dehydrogenase** |
| **Acetoacetate** / **Î²-Hydroxybutyrate** | -0.27 | **Ketone body metabolism** |
| **FAD** / **FADH2** | -0.219 | Associated with **[[Complex II]]** |
| **[[Pyruvate]]** / **Lactate** | -0.19 | **[[Anaerobic glycolysis]]** |
| **[[Oxaloacetate]]** / **Malate** | -0.19 | **Malate-aspartate shuttle** |
| **Fumarate** / **Succinate** | +0.03 | **[[Citric Acid Cycle\|TCA Cycle]]** and **Complex II** |
| **Cytochrome b** ($Fe^{3+}$/$Fe^{2+}$) | +0.08 | Component of **[[Complex III]]** |
| **[[Ubiquinone]]** / **[[Coenzyme Q]]** | +0.10 | Mobile carrier between Complexes I/II and III |
| **Cytochrome c1** ($Fe^{3+}$/$Fe^{2+}$) | +0.22 | Component of **Complex III** |
| **[[Cytochrome c]]** ($Fe^{3+}$/$Fe^{2+}$) | +0.25 | Mobile carrier between Complexes III and IV |
| **Cytochrome a** ($Fe^{3+}$/$Fe^{2+}$) | +0.29 | Component of **[[Complex IV]]** |
| **Oxygen** / **Water** | +0.82 | Final electron acceptor in **ETC** |

---

### Clinical and Biological Significance

*   **Electron Transport Chain** (**ETC**): The entire structural organization of the **ETC** within the **[[ATP Synthase|inner mitochondrial membrane]]** relies on ascending redox potentials. Electrons donated by **NADH** (-0.32 V) or **FADH2** (-0.219 V) cascade sequentially through **flavoproteins**, **iron-sulfur centers**, and **[[cytochromes]]** until they finally reach **Molecular oxygen** (+0.82 V).
*   **Energy Conservation**: The large potential difference between **NADH** and **Molecular oxygen** (-0.32 V to +0.82 V = 1.14 V difference) provides the immense thermodynamic driving force needed to pump protons across the mitochondrial membrane, generating the **[[proton motive force]]** that ultimately powers **ATP synthase**.
*   **Predictive Value**: By observing the $E_0$ values, one can mathematically predict if an oxidation-reduction reaction will proceed spontaneously and how much energy will be liberated for cellular work.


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
