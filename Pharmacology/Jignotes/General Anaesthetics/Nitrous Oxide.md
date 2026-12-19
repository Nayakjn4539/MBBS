---
status: pending
tags: []
subject: Pharmacology
topic: General Anaesthetics
up: 379
---


# Nitrous Oxide (Laughing Gas)

## Physical and Chemical Properties
*   **Appearance and Odor:** It is a colorless, non-irritating, and non-inflammable gas with a slightly sweetish odor.
*   **Density:** It is heavier than air.
*   **Storage:** Supplied under pressure as a liquid in steel medical gas cylinders that are universally color-coded blue. 

## Mechanism of Action
*   Unlike most inhalation anesthetics that mediate their effects by potentiating [[gamma-aminobutyric acid]] (GABAA) receptors, nitrous oxide does not have actions on GABAA.
*   Instead, its primary anesthetic and analgesic effects are mediated via the non-competitive antagonism of excitatory N-methyl-d-aspartate (NMDA) receptors.

## Pharmacokinetics and Pharmacodynamics
*   **Solubility:** It has a very low blood:gas partition coefficient (0.47), making it poorly soluble in blood and tissues. This allows the gas to move very rapidly in and out of the body, leading to incredibly fast induction and swift recovery.
*   **Analgesia:** Highly potent analgesic. A concentration of even 20% can produce analgesia equivalent to conventional doses of [[morphine]].
*   **Anesthesia:** It is a very weak anesthetic. Its minimum alveolar concentration (MAC) is exceptionally high (104% to 105%). Because achieving 1 MAC would require an inspired concentration greater than 100% (leaving no room for oxygen and leading to fatal [[hypoxia]]), nitrous oxide alone cannot produce a state of general anesthesia under normobaric conditions.
*   **Cardiorespiratory Effects:** It is unique among anesthetics because it does not significantly depress respiration, nor does it depress the vasomotor center; therefore, cardiovascular hemodynamics and [[blood pressure]] are generally well maintained.
*   **Muscle Relaxation:** It offers extremely poor muscle relaxation, necessitating the use of neuromuscular blockers for most surgical procedures.

> [!warning] Diagram Alert
> Flowchart illustrating the rapid alveolar uptake, systemic distribution, and subsequent rapid elimination of Nitrous Oxide, highlighting its low blood-gas solubility coefficient.

## Unique Pharmacological Phenomena

### 1. The Concentration Effect & Second Gas Effect
*   Because nitrous oxide is administered in high concentrations (e.g., 70%), it is absorbed into the pulmonary circulation very rapidly.
*   This massive uptake creates a negative pressure in the alveoli, drawing in more gas (Concentration Effect).
*   When a more potent, slower-acting volatile anesthetic (like [[isoflurane]]) is administered alongside it, this rapid alveolar shrinkage concentrates the second anesthetic, thereby speeding up its induction (Second Gas Effect).

### 2. Diffusion Hypoxia
*   During recovery, when the administration of the gas is discontinued, nitrous oxide diffuses out of the blood into the alveoli much faster than nitrogen from room air can replace it.
*   This rapid outpouring dilutes the alveolar oxygen concentration, causing a transient but potentially dangerous hypoxemia known as diffusion hypoxia.
*   **Prevention:** This is easily overcome by delivering high concentrations of inspired oxygen (100% oxygen) for the first few minutes during the recovery phase.

### 3. Expansion of Closed Gas Spaces
*   Nitrous oxide is 34 times more soluble in blood than nitrogen. Therefore, it diffuses into closed, air-filled body compartments faster than nitrogen can diffuse out.
*   If the compartment walls are compliant (e.g., bowel), the volume increases. If the walls are rigid (e.g., middle ear), the pressure rises. 

## Clinical Uses
| Clinical Scenario | Administration & Notes |
| :--- | :--- |
| **Balanced Anaesthesia** | Used primarily as a carrier and adjunct to other inhalational/intravenous anesthetics. A common mixture is 70% nitrous oxide + 30% oxygen combined with a volatile agent. This has a "MAC-sparing" effect, significantly reducing the required concentration of the volatile agent and minimizing cardiovascular/respiratory depression. |
| **Dentistry & Minor Procedures** | Frequently used in concentrations of 30% to 50% combined with oxygen to provide moderate sedation and potent analgesia. |
| **Obstetric Analgesia** | Administered as a 50:50 mixture with oxygen, commercially known as Entonox, to provide safe, titratable pain relief during childbirth without affecting uterine contractions. |

## Adverse Effects and Toxicity
*   **Hematological:** Prolonged or repeated exposure can interfere with Vitamin B12 metabolism, leading to [[megaloblastic anemia]].
*   **Nausea & Vomiting:** Mild postoperative nausea is observed, though generally less marked than with other agents.
*   **Neurological:** It increases cerebral blood flow, which inherently tends to elevate intracranial pressure.

## Contraindications
Due to its tendency to expand within closed gas-filled spaces, nitrous oxide is strictly contraindicated in the following conditions:
1.  [[Pneumothorax]] (can rapidly expand and exacerbate into a tension pneumothorax).
2.  Occluded middle ear.
3.  Acute intestinal obstruction.
4.  Intracranial air (e.g., following a pneumoencephalogram) or significantly raised intracranial pressure.
5.  Pulmonary air cysts. 

> **Mnemonic for Nitrous Oxide:** **"N2O"**
> **N**o muscle relaxation (poor muscle relaxant)
> **N**MDA receptor antagonist 
> **2**nd gas effect (speeds induction of co-administered anesthetics)
> **O**xygen required at the end (to prevent diffusion hypoxia)
> **O**bstructed cavities are contraindicated (pneumothorax, bowel obstruction)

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
