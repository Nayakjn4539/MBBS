---
status: pending
tags: []
subject: Biochemistry
topic: Electron Transport Chain
up: 269
---

# Proton motive force

### Proton Motive Force in the Electron Transport Chain

#### Definition
The proton motive force (PMF) is an **electrochemical potential gradient** generated across the [[ATP Synthase\|inner mitochondrial membrane]]. It is the essential driving force that links the transfer of electrons in the electron transport chain (ETC) to the synthesis of [[Adenosine Triphosphate|ATP]] via [[Oxidative Phosphorylation\|oxidative phosphorylation]]. 

#### Generation of the Proton Motive Force
*   During cellular respiration, reducing equivalents ([[NADH]] and FADH2) donate electrons to the electron transport chain.
*   As electrons flow through the multi-enzyme complexes towards the final electron acceptor, molecular oxygen (which is reduced to water), free energy is released.
*   This energy is utilized by specific proton pumps to actively translocate protons (H+ ions) from the mitochondrial matrix out into the [[ATP Synthase|intermembrane space]].
*   The three specific complexes acting as proton transporters are:
    *   **[[Complex I]]** (NADH-CoQ oxidoreductase)
    *   **[[Complex III]]** (CoQ-cytochrome c oxidoreductase)
    *   **[[Complex IV]]** (Cytochrome c oxidase)
*   *Note*: [[Complex II]] (Succinate-Q reductase) only transfers electrons and does not pump protons.

> [!warning] Diagram Alert
> mechanism of proton pumping across the inner mitochondrial membrane generating an electrochemical gradient

#### Components of the Gradient
The pumping of protons establishes a dual-component transmembrane gradient:
1.  **Chemical Gradient (∆pH):** The continuous ejection of protons causes the intermembrane space to become highly acidic (high H+ concentration) compared to the mitochondrial matrix.
2.  **Electrical Gradient (∆Ψ):** Because protons carry a positive charge, their accumulation renders the intermembrane space positively charged relative to the negatively charged matrix.

#### Utilization of the Gradient: [[Chemiosmotic Theory]]
*   Proposed by Peter Mitchell, the chemiosmotic theory provides the framework for understanding how the PMF drives ATP synthesis.
*   Because the inner mitochondrial membrane is highly impermeable to ions, the protons cannot freely diffuse back into the matrix to equalize the concentrations.
*   Instead, they are forced to flow back down their electrochemical gradient exclusively through a highly specific pore—the Fo domain of the ATP synthase (FoF1 ATPase) complex.
*   This exergonic return of protons acts like a rotary motor, providing the necessary energy for the catalytic F1 domain to synthesize ATP from Adenosine Diphosphate and inorganic phosphate (Pi).
*   **Stoichiometry:** The oxidation of one molecule of NADH pumps out 10 protons, driving the synthesis of approximately 2.5 to 3 ATP molecules. Conversely, FADH2 bypasses Complex I, pumping fewer protons and generating ~1.5 to 2 ATP molecules.

| Component | Role in PMF |
| :--- | :--- |
| **Complex I** | Pumps 4 protons into the intermembrane space. |
| **Complex II** | Pumps 0 protons (does not contribute to PMF). |
| **Complex III** | Pumps 4 protons into the intermembrane space. |
| **Complex IV** | Pumps 2 protons into the intermembrane space. |
| **ATP synthase** | Utilizes PMF to drive protons back into the matrix, capturing energy for ATP synthesis. |

#### Uncoupling of the Proton Motive Force
When the proton gradient is allowed to dissipate without flowing through ATP synthase, electron transport continues at a rapid rate, but oxidative phosphorylation is halted. Energy from the gradient is released as heat instead of forming ATP.
*   **Physiological Uncoupling:** Thermogenin (Uncoupling protein 1 / UCP-1) forms a dedicated proton pore in the inner mitochondrial membrane of [[Nonshivering Thermogenesis|brown adipose tissue]]. This facilitates [[thermogenesis]] (heat generation) to maintain body temperature, particularly in newborns and hibernating animals.
*   **Chemical Uncoupling:** Agents like 2,4-Dinitrophenol (DNP) destroy the proton gradient, severely impairing ATP synthesis while causing hypermetabolism and dangerously elevated body temperature.

#### Mnemonic
To easily remember which complexes actively pump protons to generate the PMF:
**"1, 3, 4 Open the Door!"** 
(Complex I, Complex III, and Complex IV open the door to pump protons out; Complex II does not).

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
