---
status: pending
tags: []
subject: Pharmacology
topic: Drugs For Constipation And Diarrhoea
up: 866
---

# Racecadotril

**Overview**
Racecadotril is a recently introduced prodrug that functions as an antisecretory agent in the management of [[diarrhoea]]. 

**Mechanism of Action**
*   **Activation:** Following administration, the prodrug is rapidly converted into its active metabolite, thiorphan.
*   **Enzyme Inhibition:** Thiorphan acts as an enkephalinase inhibitor.
*   **Preservation of Enkephalins:** By inhibiting this enzyme, it prevents the degradation of endogenous enkephalins (ENKs).
*   **Receptor Activation:** Endogenous enkephalins act primarily as delta opioid receptor agonists. 
*   **Effect on Secretion:** The enhanced action of ENKs leads to a reduction in mucosal cAMP levels, which subsequently decreases intestinal hypersecretion. 
*   **Effect on Motility:** Unlike other opioid-based antidiarrhoeals, racecadotril does not affect intestinal motility, because motility is primarily regulated through mu opioid receptors rather than delta opioid receptors. 

> [!warning] Diagram Alert
> Flowchart showing conversion of Racecadotril to Thiorphan, inhibition of enkephalinase, preservation of enkephalins, and subsequent reduction of mucosal cAMP and intestinal hypersecretion

**Pharmacokinetics**
*   The elimination half-life (t½) of the active metabolite, thiorphan, is approximately 3 hours.

**Clinical Indications**
*   **Primary Use:** Indicated for the short-term treatment of acute secretory diarrhoeas.
*   **Paediatric Use:** In stark contrast to [[loperamide]] or [[diphenoxylate]], racecadotril is safely used and is not contraindicated in children.

**Adverse Effects**
Side effects are generally mild and include:
*   Nausea
*   [[Vomiting]]
*   Drowsiness
*   Flatulence

**Dosage and Administration**
| Patient Group | Recommended Dosage | Maximum Duration |
| :--- | :--- | :--- |
| **Adults** | 100 mg TDS (Three times a day) | 7 days |
| **Children** | 1.5 mg/kg TDS (Three times a day) | 7 days |

*   **Available Formulations:** Supplied as capsules, dispersible tablets, and sachets under various brand names (e.g., CADOTRIL, RACIGYL, REDOTIL, ZEDOTT, ZOMATRIL). 

**Mnemonic to Remember Racecadotril:**
**RACE**
*   **R**educes mucosal cAMP (Decreases intestinal hypersecretion).
*   **A**cute secretory diarrhoea (Primary indication).
*   **C**hildren safe (Not contraindicated in paediatric patients).
*   **E**nkephalinase inhibitor (Mechanism of action via thiorphan).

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
