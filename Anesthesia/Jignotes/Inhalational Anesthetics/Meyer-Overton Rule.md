---
status: pending
tags: []
subject: Anesthesia
topic: Inhalational Anesthetics
up: 106
---

# Meyer-Overton Rule

# Meyer-Overton Rule in Inhalational Anesthesia

## Core Concept and Definition
The **Meyer-Overton Rule** is a foundational pharmacological concept in anesthesiology which states that the **anesthetic potency of an inhalational agent correlates directly with its lipid solubility** (specifically, its oil-water or oil-gas partition coefficient). 

*   **High Lipid Solubility** = High Anesthetic Potency.
*   **Low Lipid Solubility** = Low Anesthetic Potency.

In clinical practice, the potency of an inhalational anesthetic is measured using the **Minimum Alveolar Concentration (MAC)**. Therefore, according to this rule, lipid solubility is inversely proportional to MAC. An agent that is highly lipid-soluble requires a very low MAC to achieve surgical immobility. 

## The Unitary Hypothesis of Narcosis
For many decades, the Meyer-Overton correlation formed the basis for the **Unitary Hypothesis of Narcosis**.
*   **The Assumption:** This theory proposed that all inhalational anesthetics share a single, common molecular mechanism of action.
*   **The Proposed Mechanism:** It was believed that anesthetic molecules produced their effects simply by dissolving into specific lipophilic sites within the lipid bilayer of neuronal membranes. This accumulation was thought to cause physical disruption or expansion of the cell membrane (known as the *critical volume hypothesis* or *theory of fluidization*), thereby blocking sodium channels and preventing normal nerve conduction.

## The Modern Shift: From Lipids to Proteins
While the Meyer-Overton rule demonstrates a striking mathematical correlation, modern biophysical science has proven that the rule is only approximate and its underlying mechanistic assumption (the lipid-only theory) is deeply flawed.

*   **The Luciferase Experiment:** In the late 1970s, rigorous biophysical studies demonstrated that inhalational agents strongly inhibit the purified firefly protein *luciferase* in the complete absence of any lipids. The degree of protein inhibition perfectly correlated with anesthetic potency, proving that anesthetics act on proteins.
*   **Current Consensus:** The focus of anesthetic mechanisms has completely shifted from lipid membrane disruption to direct interaction with **cellular proteins**. Inhalational anesthetics do not significantly alter lipid membrane properties at clinically relevant concentrations. Instead, they directly bind to specific hydrophobic and hydrophilic pockets on protein receptors and ion channels, such as enhancing inhibitory GABA and glycine receptors, or blocking excitatory NMDA receptors.

## Exceptions and Flaws of the Meyer-Overton Rule
The transition away from the unitary lipid theory was driven by the observation of multiple glaring exceptions to the Meyer-Overton rule:

| Exception Type | Explanation |
| :--- | :--- |
| **Immobilizers & Convulsants** | Not all highly lipid-soluble agents produce general anesthesia. Some highly lipid-soluble molecules actually cause severe convulsions, while others (known as *immobilizers*) fail to produce an anesthetic state altogether despite their lipid solubility. |
| **The Isomer Discrepancy** | According to the rule, stereoisomers of the exact same chemical agent (which inherently have identical lipid solubility) should possess the exact same potency. However, isomers like isoflurane, enflurane, and desflurane demonstrate markedly different potencies in clinical practice. |
| **The Cut-Off Effect** | When examining a homologous series of chemical compounds, increasing the carbon chain length progressively increases lipid solubility. Based on the rule, anesthetic potency should keep rising infinitely. Instead, potency peaks and then abruptly drops off or disappears completely at a certain chain length. This is known as the *cut-off effect*. |
| **Hydrophilic Binding Sites** | Strong evidence has shown that anesthetics bind not only to lipophilic (lipid-soluble) sites but also actively bind to hydrophilic (lipid-insoluble) protein sites, an interaction the Meyer-Overton rule completely fails to account for. |

## Memory Aid: The "MICE" Exceptions
To easily remember why the Meyer-Overton Rule is no longer fully accepted, remember that the rule is full of **MICE**:

*   **M** - **M**olecules that are lipid-soluble but do not anesthetize (Convulsants and non-anesthetic Immobilizers).
*   **I** - **I**somers of the same exact drug have completely different potencies.
*   **C** - **C**ut-off effect seen in homologous chemical series, where potency suddenly drops despite increasing lipid solubility.
*   **E** - **E**nzymes and Proteins (not just lipids) are the actual primary targets of inhalational agents.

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
