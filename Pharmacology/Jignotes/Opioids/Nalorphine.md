---
status: pending
tags: []
subject: Pharmacology
topic: Opioids
up: 544
---

# Nalorphine

### Classification of Nalorphine

Nalorphine is classified as a **Mixed agonist-antagonist** within the broader category of [[Opioid analgesics]]. 

While it possesses opioid receptor blocking properties, it is fundamentally distinct from **Pure opiate antagonists** (such as [[Naloxone]], [[Naltrexone]], and Nalmefene) because it exerts intrinsic agonistic activity at certain opioid receptors.

> [!warning] Diagram Alert
> Flowchart showing the classification of opioids into agonists, mixed agonist-antagonists (including Nalorphine), and pure antagonists

### Receptor Profile and Mechanism

The pharmacological profile of Nalorphine involves complex interactions with multiple subtypes of **[[Opioid receptors]]**:
*   It acts primarily on **κ receptors** (kappa) and **σ receptors** (sigma) to produce its characteristic effects.
*   Because of its dual nature, it can both stimulate specific receptors and competitively block others, particularly when administered in the presence of full agonists.

### Clinical Characteristics and Adverse Effects

The clinical utility of Nalorphine is historically limited by its adverse effect profile, which is highly dose-dependent:
*   **Psychotomimetic effects**: Activation of κ receptors and σ receptors by Nalorphine leads to severe psychological disturbances.
*   **Unpleasant Subjective Effects**: At clinical or higher doses, it triggers distinctly unpleasant feelings, dysphoria, and hallucinations. In pharmacology, this specific adverse profile is classically termed **"nalorphine-like"**. 
*   **Comparison with [[Pentazocine]]**: Pentazocine (another mixed agonist-antagonist) produces pleasurable, morphine-like effects at lower doses. However, when the dose of Pentazocine is increased beyond 60 mg intramuscularly, the effects shift to become unpleasant and perfectly mimic the **"nalorphine-like"** Psychotomimetic effects.

### Comparison: Mixed Agonist-Antagonists vs. Pure Antagonists

| Feature | Mixed agonist-antagonists (e.g., Nalorphine) | Pure opiate antagonists (e.g., Naloxone) |
| :--- | :--- | :--- |
| **Receptor Activity** | Possesses both agonistic and antagonistic properties. | Entirely lacks agonistic actions; only blocks receptors. |
| **Subjective Effects** | Can produce distinct unpleasant/psychotomimetic effects ("nalorphine-like"). | Produces no subjective effects in the absence of an exogenous agonist. |
| **Examples in Class** | Nalorphine, Pentazocine, [[Nalbuphine]], [[Butorphanol]], [[Buprenorphine]]. | Naloxone, Naltrexone, Nalmefene. |

### Mnemonic for Mixed Agonist-Antagonists

To remember the drugs classified alongside Nalorphine as **Mixed agonist-antagonists**:

**P**lease **B**ring **N**ew **B**etter **N**arcotics:
*   **P** = Pentazocine
*   **B** = Buprenorphine
*   **N** = Nalbuphine
*   **B** = Butorphanol
*   **N** = **Nalorphine**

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
