---
status: pending
tags: []
subject: Pharmacology
topic: Local Anesthetics
up: 362
---

# Mechanisms of Local Anaesthesia

### Primary Mechanism of Action
*   **Target**: Local anesthetics act primarily by interacting with voltage-gated sodium channels located in the neuronal cell membrane.
*   **Effect**: They prevent the large transient increase in membrane permeability to sodium ions (Na+) that is normally produced by membrane depolarization.
*   **Result**: As the drug takes effect, the threshold for electrical excitability gradually increases, the rate of rise of the [[action potential]] declines, impulse conduction slows, and nerve conduction is ultimately blocked.

### Interaction with the Sodium Channel
*   The neuronal Na+ channel is a glycoprotein consisting of a large $\alpha$ subunit and smaller $\beta$ subunits. 
*   The pore of the channel contains a specific local anesthetic receptor site, located in the intracellular half of the channel (specifically, involving amino acid residues in the S6 segments of domains I, III, and IV).
*   **Channel States**: The Na+ channel exists in three main functional states:
    1.  **Resting state**: The activation gate is closed.
    2.  **Open (Activated) state**: Depolarization opens the activation gate, allowing Na+ influx.
    3.  **Inactivated state**: An inactivation gate closes the channel shortly after opening.
*   Local anesthetics exhibit a much higher affinity for the **open** and **inactivated states** of the channel compared to the resting state. By binding to the local anesthetic receptor, they stabilize the channel in the inactivated state, thereby reducing the probability of channel opening.

> [!warning] Diagram Alert
> Flowchart showing the three states of the voltage-gated sodium channel (resting, open, inactivated) and the binding of the local anesthetic molecule from the intracellular side stabilizing the inactivated state

### Role of pH and Ionization
*   Local anesthetics are weak bases that exist in equilibrium between a lipophilic **unionized form** (B) and a hydrophilic **ionized form** (cationic form, BH+) in aqueous solutions at physiological pH.
*   **Membrane Penetration**: Only the lipophilic, unionized form can diffuse across the lipid bilayer of the nerve membrane.
*   **Receptor Binding**: Once inside the axoplasm, which is slightly more acidic, the drug re-equilibrates. The ionized form (BH+) then binds to the local anesthetic receptor from the intracellular side of the Na+ channel.
*   *Clinical Implication in Infected Tissues*: In areas of tissue inflammation or [[Hospital Infection Control|infection]], the local pH is acidic. This low pH shifts the equilibrium towards the ionized form in the extracellular space, drastically reducing the amount of the unionized form available to cross the nerve membrane. As a result, local anesthetics are much less effective in inflamed or infected tissues.

### Frequency and Voltage Dependence (Use-Dependence)
*   The degree of blockade produced by a given concentration of local anesthetic depends heavily on the frequency of nerve stimulation and the [[resting membrane potential]].
*   A resting nerve is significantly less sensitive to blockade than a repetitively stimulated nerve.
*   Because the drug molecule gains access to its binding site primarily when the channel is open, and binds most tightly to the inactivated state, a higher frequency of action potentials (such as those signaling intense pain) leads to a greater degree of blockade. This phenomenon is termed **use-dependent block** or **phasic block**.

### Differential Sensitivity of Nerve Fibers
Different types of nerve fibers exhibit varying degrees of susceptibility to local anesthetic blockade.
*   **Size and Myelination**: Small diameter nerve fibers are more susceptible to blockade than large diameter fibers. Furthermore, myelinated fibers are blocked more readily than unmyelinated fibers of the same diameter.
*   **Functional Sequence of Blockade**: 
    1.  Autonomic fibers (Type B and C fibers)
    2.  Sensory fibers
    3.  Motor fibers (Type A$\alpha$ fibers)
*   **Sensory Modality Sequence**: Among sensory fibers, the sequence of sensation loss occurs in a specific order:
    1.  **Pain** (carried by small A$\delta$ and C fibers)
    2.  **Temperature** (Cold before Heat)
    3.  **Touch**
    4.  **Deep pressure**
    5.  **Proprioception**

*Mnemonic to remember the sequence of sensory loss*: **P**lease **T**ake **T**he **P**atient's **P**ulse.
(**P**ain $\rightarrow$ **T**emperature $\rightarrow$ **T**ouch $\rightarrow$ **P**ressure $\rightarrow$ **P**roprioception).

### Prolongation of Action by Vasoconstrictors
*   Most local anesthetics (with the notable exception of [[cocaine]]) are inherent vasodilators. This vasodilation promotes rapid systemic absorption and decreases their local duration of action.
*   Adding a vasoconstrictor (such as [[epinephrine]]/adrenaline) to the preparation localizes the drug at the injection site, providing three main benefits:
    1.  Prolongs the duration of local anesthesia.
    2.  Decreases the rate of systemic absorption, thus reducing the risk of systemic toxicity.
    3.  Minimizes local bleeding at the surgical site.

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
