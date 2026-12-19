---
status: pending
tags: []
subject: Biochemistry
topic: Principles Of Thermodynamics
up: 19
---

# Coupling of biological reactions

### Thermodynamic Basics in Biology

Bioenergetics (also known as biochemical thermodynamics) is the discipline that deals with the study of energy changes, including the transfer and utilization of energy, in biochemical reactions. According to the laws of Thermodynamics, reactions tend to proceed from a state of order to a state of disorder, naturally favoring the direction in which energy is released and dissipated. 

Based on their energy changes, biological reactions are broadly classified into two categories:
*   **Exergonic reactions:** Energy-releasing reactions that proceed spontaneously.
*   **Endergonic reactions:** Energy-consuming (endothermic) reactions that require an external supply of energy to proceed.

| Feature | Exergonic Reactions | Endergonic Reactions |
| :--- | :--- | :--- |
| **Energy flow** | Energy is released. | Energy is consumed. |
| **Spontaneity** | Occurs spontaneously. | Cannot occur spontaneously. |
| **Change in Free Energy ($\Delta G$)** | Negative ($\Delta G < 0$). | Positive ($\Delta G > 0$). |
| **Metabolic role** | Associated with [[Glutamic acid#Catabolism\|Catabolism]]. | Associated with Anabolism. |

### The Concept of Reaction Coupling

In living systems, many essential biosynthetic processes, cell structures, and active transport mechanisms are inherently endergonic and cannot proceed spontaneously. To overcome this thermodynamic barrier, the body employs a vital strategy known as **reaction coupling**. 

*   **Coupling Mechanism:** This is accomplished by chemically and physically linking an endergonic reaction with a highly exergonic reaction. 
*   **Thermodynamic Summation:** As long as the net Standard Free Energy Change ($\Delta G^0$) of the combined reactions is negative, the overall coupled reaction becomes spontaneous and goes to completion. 

> [!warning] Diagram Alert
> flowchart demonstrating an exergonic reaction driving an endergonic reaction through a shared chemical intermediate like ATP

### [[Adenosine Triphosphate]] (ATP): The Cellular Energy Currency

Adenosine Triphosphate (ATP) acts as the primary chemical link connecting energy-producing systems to energy-utilizing systems within the cell. 
*   ATP possesses a high group transfer potential, enabling it to transfer free energy from exergonic to endergonic processes. 
*   Because of its central role in mediating these energy transfers, ATP is universally recognized as the "energy currency" of cells.
*   ATP hydrolysis provides a massive release of free energy, which is biochemically trapped and utilized to drive otherwise unfavorable synthetic reactions.

### Classic Example: The [[Hexokinase]] Reaction

The very first step of [[Glycolysis]] involves the phosphorylation of [[Glucose]] into Glucose-6-Phosphate. This is a classic demonstration of biological coupling:

1.  **Reaction 1 (Endergonic):** The addition of inorganic phosphate to glucose (Glucose + $P_i \rightarrow$ Glucose-6-Phosphate + $H_2O$) is non-spontaneous, carrying a $\Delta G^0$ of **+13.8 kJ/mole**. 
2.  **Reaction 2 (Exergonic):** The breakdown of ATP (ATP + $H_2O \rightarrow$ ADP + $P_i$) is highly spontaneous, carrying a $\Delta G^0$ of **–30.5 kJ/mole**.
3.  **The Coupled Reaction:** The enzyme Hexokinase couples these two processes together: **Glucose + ATP $\rightarrow$ Glucose-6-Phosphate + ADP**.
4.  **Net Thermodynamics:** By mathematically summing the free energy changes (+13.8 kJ/mole and –30.5 kJ/mole), the combined reaction yields a net $\Delta G^0$ of **–16.7 kJ/mole**. Because the net value is negative, the phosphorylation of glucose becomes highly spontaneous and feasible.

### Integration of Catabolism and Anabolism

Overall [[Cellular Metabolism|Metabolism]] constitutes highly coordinated anabolic and catabolic processes. 
*   **Catabolic pathways:** Involve the degradation and oxidation of fuel molecules to release energy; they are inherently exergonic.
*   **Anabolic pathways:** Involve the synthesis and building up of complex compounds, which require energy and are inherently endergonic.
Through the coupling action of ATP, the energy yielded by catabolic reactions is efficiently harnessed to drive the metabolic demands of anabolic reactions. 

> **Mnemonic for Bioenergetics:**
> *   **EX**ergonic = Energy **EX**its (releases energy).
> *   **EN**dergonic = Energy **EN**ters (consumes energy).
> *   **CAT**abolism = **CAT**astrophe (breaking things down, releasing energy).
> *   **ANA**bolism = **A**ddition (building things up, requiring energy).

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
