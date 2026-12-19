---
status: pending
tags: []
subject: Pharmacology
topic: Pharmacokinetics
up: 10
---

# Influence of pH on Drugs

### Principles of Drug Ionization
Most pharmaceutical agents are either weak acids or weak bases. In a biological solution, these drugs exist in a state of equilibrium between two forms:
*   **Un-ionized form**: This form is non-polar and highly lipid-soluble. It can easily cross [[Cell Membrane|cell membranes]] via passive diffusion.
*   **Ionized form**: This form is polar, charged, and water-soluble. It is repelled by the lipid bilayer of cell membranes and cannot easily cross them; it is also more readily excreted by the kidneys.

The distribution of a drug between its ionized and un-ionized forms is entirely dependent on two factors:
1.  The ambient **pH** of the biological medium (e.g., gastric juice, blood, urine).
2.  The **pKa** (acid dissociation constant) of the drug, which is the specific pH at which the drug exists as 50% ionized and 50% un-ionized.

**The Henderson-Hasselbalch Equation**
This mathematical principle determines the exact ratio of the ionized to the un-ionized form of a drug at a specific pH. 
*   **For a weak acid**: $pH = pKa + \log \frac{[Ionized]}{[Un-ionized]}$
*   **For a weak base**: $pH = pKa + \log \frac{[Un-ionized]}{[Ionized]}$

> [!warning] Diagram Alert
> flowchart showing the relationship between ambient ph, the pka of a drug, and the resulting proportion of ionized versus unionized drug molecules

### Effect of pH on Drug Absorption
The absorption of a drug across a biological membrane is heavily dictated by its ionization state. Drugs are optimally absorbed when they are in their un-ionized, lipid-soluble state.
*   **Acidic drugs**: Weakly acidic drugs (e.g., [[aspirin]], [[barbiturates]], penicillin) remain predominantly un-ionized in an acidic environment. Therefore, they are rapidly and highly absorbed from the highly acidic environment of the stomach (pH ~1.5 - 2.5).
*   **Basic drugs**: Weakly basic drugs (e.g., ephedrine, [[morphine]], [[pethidine]]) remain predominantly un-ionized in a basic or alkaline environment. Thus, they are poorly absorbed in the stomach but are rapidly absorbed once they reach the more alkaline medium of the small intestine (pH ~6.0 - 8.0).

*Mnemonic:* **"Like absorbs Like"** â€” Acidic drugs absorb best in an acidic pH; Basic drugs absorb best in a basic pH.

### Ion Trapping
Ion trapping is a pharmacokinetic phenomenon that occurs when a drug crosses a cell membrane and enters a body compartment with a different pH, causing the drug to suddenly become ionized. Because the newly ionized drug cannot readily diffuse back across the lipid membrane, it becomes "trapped" and accumulates in that specific compartment.
*   **Clinical Example**: If a basic drug is administered intravenously, it circulates in the blood (pH 7.4). When the drug reaches the highly acidic stomach via mucosal blood flow, it diffuses into the gastric lumen. Because the gastric pH is highly acidic, the basic drug quickly ionizes. The ionized form cannot diffuse back into the blood, leading to the accumulation or trapping of the drug in the stomach. 
*   This principle also explains why certain basic drugs can accumulate in [[Breast milk is ideal & only food for infants till 6 months of age|breast milk]], which is slightly more acidic than [[Blood|blood plasma]].

### Effect of pH on Drug Excretion (Toxicity Management)
The principle of pH-dependent ionization is a critical tool utilized in clinical toxicology to enhance the renal elimination of drugs in cases of drug poisoning or drug overdose. By therapeutically altering the urinary pH, a clinician can increase the fraction of the ionized drug in the renal tubules. This prevents the drug from being reabsorbed back into the bloodstream and promotes its rapid excretion in the urine.

*   **Forced alkaline diuresis**: The urine is intentionally alkalinized using intravenous [[sodium bicarbonate]]. This is the treatment of choice for toxicity caused by **weakly acidic drugs**. In alkaline urine, acidic drugs ionize, become highly water-soluble, and are "trapped" in the tubular fluid for excretion.
    *   *Indications*: Overdose of [[Aspirin (Acetyl Salicylic Acid)|salicylates]] (aspirin), [[phenobarbitone]], or [[methotrexate]].
*   **Forced acid diuresis**: The urine is intentionally acidified using ammonium chloride or [[Vitamin C|ascorbic acid]]. This promotes the excretion of **weakly basic drugs**. In acidic urine, basic drugs ionize and are prevented from undergoing tubular reabsorption.
    *   *Indications*: Overdose of amphetamines, morphine, or [[quinine]].

### Summary of pH Effects on Pharmacokinetics

| Drug Type | Medium pH | Primary State of Drug | Lipid Solubility | Impact on Absorption | Impact on Renal Excretion |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Weak Acid** | Acidic | Un-ionized | High | High Absorption | High Reabsorption (Low excretion) |
| **Weak Acid** | Alkaline | Ionized | Low | Low Absorption | Low Reabsorption (High excretion) |
| **Weak Base** | Alkaline | Un-ionized | High | High Absorption | High Reabsorption (Low excretion) |
| **Weak Base** | Acidic | Ionized | Low | Low Absorption | Low Reabsorption (High excretion) |

*Mnemonic for Toxicology Management:*
**"Acidic drugs need Bases to leave, Basic drugs need Acids to leave."**
*(For acidic drug poisoning, administer a base like sodium bicarbonate. For basic drug poisoning, administer an acid like ammonium chloride).*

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
