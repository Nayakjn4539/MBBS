---
status: pending
tags: []
subject: Biochemistry
topic: Citric Acid Cycle
up: 244
---

# Redox Potentials of Citric Acid Cycle

### Basics of Biological Oxidation and Redox Potential
Redox potential (E0) represents the inherent tendency of a redox couple to either lose or gain electrons. It is measured in volts (V). 
*   **Oxidation:** Loss of electrons.
*   **Reduction:** Gain of electrons.
*   **Direction of flow:** Electrons naturally flow from a highly negative redox potential (stronger reducing agents/electron donors) to a more positive redox potential (stronger oxidizing agents/electron acceptors). 

In the Tricarboxylic Acid Cycle (TCA Cycle), intermediate substrates are progressively oxidized. The extracted electrons are transferred to universal electron carriers, namely Nicotinamide Adenine Dinucleotide (NAD+) and Flavin Adenine Dinucleotide (FAD), driving the production of [[Adenosine Triphosphate|ATP]] through the [[Electron Transport Chain]].

> [!warning] Diagram Alert
> Flowchart illustrating the transfer of electrons from TCA cycle intermediates with negative redox potentials down the gradient to oxygen, the final electron acceptor

### Oxidation-Reduction Reactions in the Tricarboxylic Acid Cycle
The Tricarboxylic Acid Cycle contains four distinct oxidation-reduction (redox) reactions. As the cycle progresses, the redox potentials of the intermediates dictate which electron carrier (NAD+ or FAD) is thermodynamically capable of accepting the electrons.

#### 1. Standard Redox Potentials of Key TCA Couples
Understanding the standard reduction potentials of these couples explains the chemical logic behind the cycle's design:

| Redox Couple | Standard Redox Potential (E0 in Volts) |
| :--- | :--- |
| **NAD+ / NADH** | -0.32 V |
| **FAD / FADH2** | -0.219 V |
| **Oxaloacetate / Malate** | -0.19 V (to -0.17 V) |
| **Fumarate / Succinate** | +0.03 V |
| **Oxygen / Water** | +0.82 V |

#### 2. NAD+-Dependent Dehydrogenations (Highly Exergonic)
Three of the four oxidation steps in the Tricarboxylic Acid Cycle utilize NAD+ as the electron acceptor. Because the NAD+/NADH couple has a highly negative redox potential (-0.32 V), it readily accepts electrons from substrates that have an even more negative potential.
*   **Isocitrate to $\alpha$-Ketoglutarate:** Catalyzed by [[Isocitrate Dehydrogenase]]. 
*   **$\alpha$-Ketoglutarate to Succinyl-CoA:** Catalyzed by the $\alpha$-Ketoglutarate Dehydrogenase Complex. 
Both of these reactions are oxidative decarboxylations. They are highly exergonic, essentially irreversible, and easily reduce NAD+ to [[NADH]].

### Variations and Thermodynamic Hurdles in the Cycle

#### Why [[Coenzymes and Cofactors of Citric Acid Cycle|Succinate Dehydrogenase]] Requires FAD instead of NAD+
The conversion of Succinate to Fumarate highlights a crucial shift in redox potential during the cycle. 
*   The **Fumarate/Succinate** redox couple has a positive standard reduction potential of **+0.03 V**.
*   The **NAD+/NADH** couple has a standard reduction potential of **-0.32 V**.
*   *Thermodynamic constraint:* Electrons cannot spontaneously flow from a more positive potential (+0.03 V) to a highly negative potential (-0.32 V). Therefore, NAD+ is not a strong enough oxidizing agent to accept electrons from Succinate.
*   *The Solution:* The enzyme Succinate Dehydrogenase utilizes covalently bound FAD as its prosthetic group. The FAD/FADH2 couple has a compatible redox potential (approx -0.219 V) capable of accepting these electrons. Succinate Dehydrogenase is uniquely embedded in the inner mitochondrial membrane as Complex II of the Electron Transport Chain, feeding electrons directly to [[Ubiquinone]] (Coenzyme Q, +0.10 V).

#### The Thermodynamic Hurdle of Malate Dehydrogenase
The final step of the cycle, the oxidation of L-Malate to [[Oxaloacetate]] by Malate Dehydrogenase, presents a significant energetic barrier.
*   The **Oxaloacetate/Malate** couple has a redox potential of **-0.19 V**.
*   The reaction utilizes NAD+ (-0.32 V) to form NADH.
*   *Thermodynamic constraint:* Transferring electrons from a potential of -0.19 V to -0.32 V is thermodynamically highly unfavorable under standard conditions ($\Delta G^\circ$ = +29.7 kJ/mol) because it forces electrons "uphill" against the redox gradient.
*   *The Solution:* In intact cells, the reaction is continuously pulled forward because the product, Oxaloacetate, is rapidly consumed by the highly exergonic Citrate Synthase reaction in the very next step. This keeps the intracellular concentration of Oxaloacetate extremely low (less than $10^{-6}$ M), driving the equilibrium of the Malate Dehydrogenase reaction toward product formation despite the unfavorable standard redox potentials.

### Fun Mnemonic for TCA Cycle Substrates
To remember the sequence of substrates undergoing oxidation (and their redox logic):
**"Citrate Is Krebs' Starting Substrate For Making Oxaloacetate"**
*   **C**itrate
*   **I**socitrate (NAD+ oxidation step)
*   $\alpha$-**K**etoglutarate (NAD+ oxidation step)
*   **S**uccinyl-CoA
*   **S**uccinate (FAD oxidation step due to positive redox potential)
*   **F**umarate
*   **M**alate (NAD+ oxidation step against standard redox gradient)
*   **O**xaloacetate

### Funneling into the Electron Transport Chain
Ultimately, the variation in redox potentials within the Tricarboxylic Acid Cycle serves to capture high-energy electrons into NADH (-0.32 V) and FADH2 (-0.219 V). These carriers deliver their electrons to the Electron Transport Chain. From there, electrons cascade down a series of incrementally increasing redox potentials—through [[Cytochrome c]] and other complexes—until they reach molecular oxygen (+0.82 V), the final and most electropositive electron acceptor. The massive release of free energy across this redox drop is conserved to pump protons and drive [[Oxidative Phosphorylation]].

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
