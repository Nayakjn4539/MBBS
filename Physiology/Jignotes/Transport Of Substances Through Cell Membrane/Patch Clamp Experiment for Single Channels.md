---
status: pending
tags: []
subject: Physiology
topic: Transport Of Substances Through Cell Membrane
up: 54
---

# Patch Clamp Experiment for Single Channels

### DEFINITION AND BACKGROUND
The patch clamp technique is a highly sensitive electrophysiological method used to measure and study the flow of ionic currents through individual ion channels and membrane transporters in isolated living cells or tissue sections. 
* **Inventors:** Developed by Erwin Neher and Bert Sakmann, who were awarded the Nobel Prize in Physiology or Medicine in 1991 for this discovery.

### PRINCIPLE AND PROCEDURE
The technique allows researchers to isolate a tiny portion of a cell surface to observe the electrical behavior of single proteins.

1. A highly polished glass micropipette filled with a specific electrolyte solution is carefully positioned against the [[cell membrane]].
2. Gentle suction is applied through the pipette.
3. This creates a high-resistance seal (a tight seal) between the glass rim and the lipid bilayer of the cell.
4. The small patch of isolated membrane at the pipette tip typically contains only one or a few ion channels.
5. Electrodes placed inside the pipette and in the surrounding bath solution are connected to a highly sensitive amplifier.
6. This setup records minute electrical currents flowing across the membrane, which are measured in picoamperes (pA).

> [!warning] Diagram Alert
> patch clamp technique showing the micropipette sealed to the cell membrane and the different recording configurations

### RECORDING CONFIGURATIONS
Depending on the specific research question, the patch clamp setup can be modified into several distinct configurations:

| Configuration | Description | Primary Application |
| :--- | :--- | :--- |
| **Cell-attached patch** | The cell membrane patch remains completely intact and attached to the living cell. | Recording single-channel currents under physiological conditions without disrupting the intracellular environment. |
| **Inside-out patch** | The micropipette is pulled away, tearing the patch of membrane off the cell. This exposes the cytoplasmic surface of the ion channel to the outside bath solution. | Studying the effects of intracellular substances, like [[second messengers]] or intracellular ions, on channel behavior. |
| **Whole-cell patch** | Following a cell-attached seal, brief, strong suction is applied to rupture the membrane patch, creating direct access to the [[cytoplasm]]. | Recording macroscopic whole-cell currents from all active channels across the entire cell membrane simultaneously. |

*Mnemonic to remember the three main patch clamp configurations:*
**C**ats **W**ill **I**nvestigate
**C**ell-attached
**W**hole-cell
**I**nside-out

### CHARACTERISTICS OF SINGLE-CHANNEL RECORDINGS
When observing the electrical activity of a single ion channel (such as a voltage-gated sodium channel or potassium channel), the recording shows unique properties:
* **All-or-None Principle:** The channels flip rapidly between a fully open state and a fully closed state. There are no partial openings.
* **Step-like Deflections:** Because of the sudden opening and closing, the recorded current trace appears as square, step-like deflections rather than smooth curves.
* **Probability of Opening:** While the amplitude of the current through a single channel is relatively constant, changing the [[membrane potential]] (voltage) alters the *probability* and *duration* of the channel being in the open state.

### CLINICAL AND RESEARCH APPLICATIONS
The invention of the patch clamp technique revolutionized cellular neurophysiology and pharmacology. Major applications include:
* **Understanding Disease Pathophysiology:** Identifying the defective regulation of ion channels underlying a host of channelopathies. For example, studying the mutated CFTR chloride channel in [[cystic fibrosis]] or altered channel activity in [[diabetes mellitus]].
* **Drug Mechanisms:** Observing exactly how pharmacological agents interact with their targets. It is widely used to test the mechanism of action of drugs like [[calcium channel blockers]] or potassium channel blockers.
* **Basic Electrophysiology:** Studying the precise gating mechanisms, kinetics, and behavior of specific ion channels across different excitable tissues (e.g., neurons, cardiac myocytes, and skeletal muscle fibers).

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
