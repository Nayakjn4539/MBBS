---
status: pending
tags: []
subject: Pharmacology
topic: Adrenergic Drugs
up: 97
---

# Mirabegron

### Overview
Mirabegron is a novel, orally active sympathomimetic agent that acts as a selective beta-3 adrenergic agonist. It represents a major advancement in the pharmacological management of urological disorders, specifically targeting the [[Autonomic Nervous System|sympathetic nervous system]] control of the lower [[Pharmacological Actions and Adverse Effects of Direct Agonists of Cholinergics#Urinary Tract|urinary tract]].

### Mechanism of Action
*   **Target Receptor:** Selectively binds to and stimulates beta-3 adrenergic receptors ($\beta_3$ receptors).
*   **Receptor Location:** In the human body, $\beta_3$ receptors are predominantly located in adipose tissue (where they mediate [[lipolysis]]) and on the detrusor muscle of the [[urinary bladder]].
*   **Physiological Effect:** Activation of these receptors upregulates the adenylyl cyclase pathway, increasing intracellular [[cyclic AMP]] (cAMP) levels.
*   **Therapeutic Result:** This signaling cascade promotes smooth muscle relaxation of the detrusor muscle during the storage phase of the micturition cycle. Consequently, it increases bladder capacity without interfering with the strength of normal bladder emptying (which is predominantly driven by parasympathetic nervous system activity via [[muscarinic receptors]]).

> [!warning] Diagram Alert
> Flowchart showing Mirabegron binding to beta-3 receptors on the detrusor muscle, the subsequent elevation of cAMP, leading to detrusor smooth muscle relaxation and increased bladder storage capacity

### Clinical Indications
Mirabegron is indicated for the treatment of overactive bladder (OAB) syndrome. It effectively relieves the classical symptom triad:
1.  Urge urinary incontinence
2.  Urinary urgency
3.  Urinary frequency

*Clinical Pearl:* It serves as an excellent alternative therapeutic option for patients who either do not respond to or cannot tolerate the classical anticholinergic side effects (such as dry mouth, [[constipation]], and cognitive impairment) associated with traditional antimuscarinic drugs (e.g., oxybutynin, tolterodine, solifenacin).

### Pharmacokinetics
| Parameter | Description |
| :--- | :--- |
| **Absorption** | Administered orally, typically formulated as an extended-release tablet to allow once-daily dosing. |
| **Distribution** | Extensively bound to [[plasma proteins]] (approximately 71%). |
| **Metabolism** | Undergoes extensive hepatic metabolism via multiple pathways, including [[cytochrome P450]] enzymes (primarily CYP3A4 and CYP2D6) and butyrylcholinesterase. |
| **Excretion** | Eliminated through both urine and feces. Dose adjustments are strictly required in patients with severe renal impairment or moderate hepatic impairment. |

### Adverse Effects
While generally better tolerated than antimuscarinic agents, Mirabegron exhibits some off-target sympathomimetic effects:
*   **Cardiovascular:** Can cause [[Systemic hypertension|hypertension]] (dose-dependent increases in [[blood pressure]]), [[tachycardia]], and palpitations. It is relatively contraindicated in patients with severe, uncontrolled hypertension.
*   **Genitourinary:** Increased incidence of [[Treatment of Urinary Tract Infections|urinary tract infections]] (UTIs).
*   **Neurological:** Headache and dizziness.
*   **Gastrointestinal:** Mild nausea and occasionally constipation (though significantly less than with standard anticholinergic therapy).

### Significant Drug Interactions
*   **CYP2D6 Inhibition:** Mirabegron is a moderate inhibitor of the CYP2D6 enzyme. It can increase the systemic exposure and potential toxicity of drugs metabolized by this pathway, such as metoprolol, [[desipramine]], and [[flecainide]].
*   **Digoxin:** Concomitant use may increase the plasma concentrations of [[digoxin]]. When initiating Mirabegron in a patient already on digoxin, the lowest dose of digoxin should be utilized and therapeutic drug monitoring is advised.

### Mnemonic
To easily recall the core pharmacological profile of Mirabegron, remember the acronym **MIRA-B-3**:
*   **M**uscle relaxation (relaxes the detrusor muscle)
*   **I**ncontinence treated (specifically urge incontinence)
*   **R**aises blood pressure (key cardiovascular side effect to monitor)
*   **A**lternative to antimuscarinics (great for avoiding dry mouth)
*   **B-3** = Beta-3 adrenergic agonist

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
