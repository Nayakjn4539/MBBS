---
status: pending
tags: []
subject: Biochemistry
topic: Cholesterol
up: 384
---

# Regulation of Cholesterol Synthesis

The biosynthesis of cholesterol is a highly regulated, energy-consuming process that adjusts based on dietary intake and cellular energy levels. The committed, rate-limiting enzyme in cholesterol biosynthesis is [[HMG-CoA reductase]] (3-hydroxy-3-methylglutaryl-CoA reductase), which catalyzes the conversion of HMG-CoA to [[Mevalonate Pathway\|mevalonate]]. 

Regulation occurs at multiple levels to maintain optimal cholesterol homeostasis:

#### 1. Sterol-Dependent Regulation of Gene Expression (Feedback Regulation)
Long-term control of [[cholesterol synthesis]] is managed by altering the transcription rate of the HMG-CoA reductase gene. This relies on a transcription factor called [[SREBP pathway|SREBP]] (sterol regulatory element-binding protein).

*   **When Intracellular Cholesterol Levels are Low:**
    *   Inactive SREBP is embedded in the membrane of the [[endoplasmic reticulum]] (ER). It associates closely with a sterol-sensing protein called SCAP (SREBP cleavage-activating protein).
    *   SCAP escorts SREBP from the ER to the [[Golgi apparatus]].
    *   In the Golgi, two specific proteases (S1P and S2P) sequentially cleave SREBP, releasing its soluble, active amino-terminal regulatory domain.
    *   This active domain translocates to the [[nucleus]] and binds to a specific DNA sequence called the SRE (sterol regulatory element).
    *   Binding to the SRE upregulates the transcription of genes encoding HMG-CoA reductase and the [[High Density Lipoprotein|LDL receptor]], thereby increasing both endogenous cholesterol synthesis and exogenous cholesterol uptake.
*   **When Intracellular Cholesterol Levels are High:**
    *   Excess cholesterol or oxysterols bind directly to SCAP.
    *   This sterol binding induces a conformational change that causes the SCAP-SREBP complex to bind to an ER retention protein known as Insig (insulin-induced gene protein).
    *   The complex is trapped in the ER, preventing SREBP activation. 
    *   Consequently, the transcription of the HMG-CoA reductase gene decreases, halting excess cholesterol production.

> [!warning] Diagram Alert
> flowchart illustrating the scap and srebp pathway regulating hmg-coa reductase gene transcription

#### 2. Covalent Modification (Phosphorylation/Dephosphorylation)
Short-term, rapid regulation of HMG-CoA reductase is achieved through reversible covalent modification based on the cellular energy state.

*   **Active State:** The enzyme is fully active in its **dephosphorylated state**.
*   **Inactive State:** The enzyme is inactive in its **phosphorylated state**.
    *   Phosphorylation is catalyzed by AMP-activated protein kinase (AMPK). 
    *   AMPK is activated by a high AMP/ATP ratio (a signal of low cellular energy). Thus, when ATP levels drop, cholesterol synthesis (which requires substantial ATP) is immediately shut down to conserve energy.
    *   Dephosphorylation is catalyzed by phosphoprotein phosphatase, which reactivates HMG-CoA reductase when cellular energy levels are restored.

#### 3. Hormonal Regulation
Hormones regulate cholesterol synthesis primarily by modulating both the covalent modification state and the gene expression of HMG-CoA reductase.

| Hormonal Effect | Hormones Involved | Mechanism of Action |
| :--- | :--- | :--- |
| **Upregulate Synthesis** | [[Insulin]], [[Thyroxine]] (Thyroid hormone) | Promote the dephosphorylation (activation) of HMG-CoA reductase and stimulate its gene transcription. |
| **Downregulate Synthesis** | [[Glucagon]], [[Glucocorticoids]] | Promote the phosphorylation (inactivation) of HMG-CoA reductase via cAMP-dependent pathways and repress its synthesis. |

> **Mnemonic for Hormonal Regulation:**
> **I**nsulin and **T**hyroxine **I**nitiate **T**he synthesis.
> **G**lucagon and **G**lucocorticoids **G**rind it to a halt.

#### 4. Proteolytic Degradation of HMG-CoA Reductase
High intracellular concentrations of cholesterol and its derivatives (such as 24-hydroxycholesterol and other oxysterols) also regulate the enzyme's lifespan. 
*   These sterols bind directly to the transmembrane domain of HMG-CoA reductase.
*   This binding induces a structural change that promotes the enzyme's association with Insig.
*   The interaction with Insig triggers the ubiquitination of HMG-CoA reductase, targeting it for rapid destruction by [[Waste Disposal)#Proteasomes|proteasomes]].

#### 5. Regulation of Intracellular Cholesterol Storage
*   High intracellular levels of cholesterol activate the enzyme ACAT (acyl-CoA cholesterol acyltransferase).
*   ACAT catalyzes the esterification of free cholesterol into highly hydrophobic cholesteryl esters, which are stored safely inside cytosolic lipid droplets.
*   This mechanism prevents the toxic accumulation of free cholesterol within cell membranes while contributing to the overall feedback loop that suppresses HMG-CoA reductase.

#### 6. Nutritional and Dietary Regulation
*   **Dietary Cholesterol:** A high intake of dietary cholesterol suppresses endogenous hepatic cholesterol synthesis by causing feedback inhibition of HMG-CoA reductase (suppressing transcription via the SREBP pathway and promoting enzyme degradation).
*   **Fasting and Starvation:** Fasting decreases the activity of HMG-CoA reductase while simultaneously diverting available acetyl-CoA towards [[ketogenesis]] (the formation of [[ketone bodies]]) rather than lipid synthesis.

#### 7. Pharmacological Inhibition
[[HMG-CoA Reductase Inhibitors|Statins]] (e.g., [[lovastatin]], [[atorvastatin]], [[simvastatin]], [[pravastatin]]) are the cornerstone drugs used for the clinical treatment of [[hypercholesterolemia]].
*   They are structural analogs of HMG-CoA.
*   They act as reversible, competitive inhibitors of HMG-CoA reductase.
*   By inhibiting this rate-limiting step, statins decrease intracellular cholesterol levels. This low intracellular cholesterol triggers the SREBP pathway, which drastically upregulates the expression of LDL receptors on the cell surface, leading to increased clearance of [[Lipid Metabolism And Transport/Cholesterol\|LDL cholesterol]] from the blood.

> [!warning] Diagram Alert
> mechanism of action of statin drugs competitively inhibiting hmg-coa reductase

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
