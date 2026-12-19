---
status: pending
tags: []
subject: Pharmacology
topic: Pharmacodynamics
up: 43
---

# Antagonism

### Antagonism in Pharmacodynamics

Antagonists are drugs that bind to a specific receptor without producing a functional response, meaning they completely lack intrinsic efficacy. The primary pharmacological action of an antagonist is to block or inhibit the effects of [[Mechanism of Drug Action - Receptors#Agonists|agonists]] at the receptor site. The concept of antagonism is broadly classified into different types based on the mechanism of interaction between the drugs and their targets. 

#### 1. Receptor Antagonism (Pharmacodynamic Antagonism)
This type of antagonism involves two drugs interacting with the same receptor or receptor complex.

*   **Competitive Antagonism**
    *   In this interaction, competitive antagonists actively compete with the agonist for binding to the exact same recognition site (the orthosteric site) on the receptor.
    *   This blockade can typically be overcome by increasing the concentration of the agonist. 
    *   On a logarithmic dose-response curve (DRC), a competitive antagonist causes a parallel rightward shift of the curve.
    *   The maximum clinical effect or efficacy (Vmax) of the agonist remains constant.
    *   The potency of the agonist decreases, which is reflected by an increase in the Km value.
    *   This category can be further subdivided into reversible (equilibrium competitive) and irreversible (non-equilibrium competitive) antagonism.
*   **Non-Competitive Antagonism**
    *   Non-competitive antagonists either prevent the agonist from binding to the receptor entirely or prevent the bound agonist from successfully activating the receptor. 
    *   These agents often act by binding to a completely different site (an allosteric site) or by interfering with down-stream signal transduction events after receptor activation.
    *   On a logarithmic dose-response curve, this antagonism causes a downward shift or a reduction in the height of the curve.
    *   The efficacy (Vmax) of the agonist is significantly decreased.
    *   The potency of the agonist remains constant, meaning the Km value is unchanged.

> [!warning] Diagram Alert
> dose-response curves showing a rightward shift for competitive antagonism and a downward shift for non-competitive antagonism

| Feature | Competitive Antagonism | Non-Competitive Antagonism |
| :--- | :--- | :--- |
| **Binding Site** | Same site as the agonist | Different site (allosteric site) or downstream |
| **Efficacy (Vmax)** | Remains Constant | Decreased |
| **Potency ([[Michaelis-Menten theory\|Km]])** | Decreased (Higher Km) | Remains Constant |
| **Dose-Response Curve Shift** | Rightward shift | Downward shift (reduced height) |

**Mnemonic to remember DRC changes:**
*   **C**ompetitive keeps **C**apacity (**C**onstant Efficacy) but shifts right.
*   **N**on-competitive **N**eutralizes height (Decreased Efficacy).

#### 2. Chemical Antagonism
*   Chemical antagonists are drugs or compounds that inhibit the physiological effects of other substances through a direct chemical interaction. 
*   This mechanism directly inactivates the target substance without requiring any interaction at a cellular receptor.

#### 3. Physiological Antagonism
*   Physiological antagonism occurs when two distinct drugs act via completely different physiological mechanisms or pathways to produce opposite physiological effects.
*   The overall physiological response is decreased, but the drugs do not compete for the same receptor.

#### Receptor States and Allosteric Modulation
*   **Neutral Antagonist**: According to the two-state model of receptor activity, a neutral antagonist has an equal affinity for both the active (Ra) and inactive (Ri) receptor conformations. It does not alter the basal equilibrium of the receptor but blocks other ligands from binding.
*   **Inverse Agonist**: This is a drug that selectively binds to the inactive receptor conformation (Ri), thereby actively decreasing the basal or constitutive activity of the receptor to produce an effect opposite to that of a conventional agonist.
*   **Negative Allosteric Modulator (NAM)**: A form of antagonism where the drug binds to a site distinct from the orthosteric site (an allosteric site) and induces a conformational change that reduces the receptor's affinity for the agonist or impairs its capacity for activation.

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
