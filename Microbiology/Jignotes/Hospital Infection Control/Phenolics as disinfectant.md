---
status: pending
tags: []
subject: Microbiology
topic: Hospital Infection Control
up: 446
---

# Phenolics as disinfectant

### Phenolics in Hospital Infection Control

#### Historical Background
*   **Origin:** Introduced by [[Joseph Lister]] (the "father of antiseptic surgery") in 1867.
*   **Original Name:** Originally known as [[carbolic acid]].
*   **Source:** Produced via the distillation of coal tar between temperatures of 170°C and 270°C.

#### Classification and Level of Disinfection
*   **Level:** Classified as intermediate-level disinfectants.
*   **Spectrum of Activity:** They are bactericidal, fungicidal, and virucidal (particularly against enveloped viruses), and exhibit variable activity against mycobacteria. They are **not** effective against [[Spores#Bacterial Spores|bacterial spores]] or non-enveloped viruses.
*   **Bacterial Sensitivity:** In general, they are more active against Gram-positive bacteria than Gram-negative bacteria.

#### Mechanism of Action
*   **Primary Action:** They cause severe cell membrane damage and disrupt the lipid bilayer of the microorganism.
*   **Secondary Action:** Membrane disruption leads to the leakage of intracellular contents, culminating in cell lysis and the denaturation of bacterial proteins.

> [!warning] Diagram Alert
> schematic representation of a bacterial cell membrane showing disruption and leakage of intracellular contents due to the chemical action of phenolic compounds

#### Advantages vs. Disadvantages

| Feature | Description |
| :--- | :--- |
| **Advantages** | Highly reliable in clinical settings because they **retain antimicrobial activity in the presence of organic matter** (such as pus, [[blood]], feces, and sputum). |
| **Disadvantages** | Pure phenol is highly toxic, readily absorbed through the skin, and strictly **corrosive to skin** and irritant to human tissues. |

#### Types of Phenolic Compounds

**1. Phenolics as Disinfectants (Environmental Use)**
Due to their high toxicity and irritant properties, these are strictly used on inanimate objects and environmental surfaces (e.g., hospital floors, laboratory surfaces, and medical waste).
*   **Cresol (2-4%):** Widely used for general disinfection, including sharp instruments.
*   **Lysol (2-5%):** A commercial preparation consisting of a mixture of various phenolics.
*   **Xylenol**
*   **Ortho-phenylphenol**

**2. Phenolics as Antiseptics (Living Tissue Use)**
Certain chemically modified phenol derivatives (such as bisphenols) are formulated to be less irritating to the skin. They can persist on the skin for extended periods, making them excellent antiseptics for routine clinical use.
*   **Chloroxylenol:** The active antimicrobial ingredient in commercial preparations like Dettol.
*   **Hexachlorophene:** Used primarily as a deodorant and preservation agent.
*   **Triclosan:** Widely used for skin antisepsis and antiplaque activity.
*   **Chlorhexidine:** Commonly used in [[hand hygiene]] protocols and surgical scrubbing.

#### Easy-to-Remember Mnemonic
To easily recall the key characteristics of phenolics in exams, use the mnemonic **PHENOL**:
*   **P** - **Plasma membrane disruption** (Core mechanism of action)
*   **H** - **Hospital floors** (Major site of application for phenolic disinfectants)
*   **E** - **Effective in organic matter** (Key advantage over other disinfectants like halogens)
*   **N** - **Not sporicidal** (Remember they are only intermediate-level disinfectants)
*   **O** - **Ortho-phenylphenol** (A classic example of a hospital phenolic)
*   **L** - **Lister** (Introduced by Joseph Lister)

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
