---
status: pending
tags: []
subject: Pharmacology
topic: Cvs-Antihypertensive Drugs
up: 634
---

# Hypertension in Pregnancy

### Classification of Hypertension in Pregnancy
[[Cardiovascular Diseases|Hypertension]] in pregnant women is a critical clinical scenario that requires careful management to protect both maternal and fetal health. It is broadly classified into two categories based on the time of onset:

1. **[[Chronic Hypertension]]**: Hypertension that precedes pregnancy or manifests before 20 weeks of gestation. It shares considerable overlap in pathogenesis with essential hypertension. These patients require careful monitoring as they are at increased risk for developing gestational diabetes and superimposed [[preeclampsia]].
2. **Pregnancy-Induced Hypertension / Preeclampsia**: Presents after 20 weeks of gestation as new-onset hypertension accompanied by [[proteinuria]] (>300 mg of urinary protein/24 hours). It involves placenta-derived factors that impair maternal vascular integrity and endothelial function, leading to peripheral edema, renal dysfunction, hepatic dysfunction, and in severe cases, [[seizures]] ([[Eclampsia]]).

> [!warning] Diagram Alert
> flowchart showing the management algorithm for hypertension in pregnancy, differentiating between chronic hypertension and preeclampsia, and outlining the primary pharmacological choices versus delivery of the fetus

### Safe and Preferred Antihypertensive Drugs 
The choice of antihypertensive drugs in pregnancy is heavily restricted due to the potential for teratogenic effects and fetal harm. The following drugs have an established safety record for the fetus and mother:

*   **Labetalol**: A combined alpha-1 adrenergic antagonist and non-selective beta blocker. It is currently preferred by many experts as the first-line agent for pregnancy-induced hypertension. 
    *   *Dosage:* Typically 100 mg twice daily.
*   **Methyldopa**: A centrally acting alpha-2 adrenergic agonist. It acts as a prodrug that is converted in the [[central nervous system]] to methylnorepinephrine, reducing sympathetic outflow. It has a long-standing, proven record of safety for both the mother and the fetus. 
    *   *Dosage:* Usually initiated at 250 mg twice daily.
*   **Nifedipine**: A calcium channel blocker that relaxes vascular smooth muscle. It is considered a safe and effective oral option for managing blood pressure in pregnancy. 
    *   *Dosage:* 30 mg once daily.
*   **Hydralazine**: A direct vasodilator acting primarily on arteries and arterioles. It is widely accepted for controlling blood pressure in pregnancy-induced hypertension and is often used parenterally in hypertensive emergencies like preeclampsia and eclampsia.

> **Mnemonic for Safe Antihypertensives in Pregnancy:**
> **H**ypertensive **M**others **L**ove **N**ifedipine
> *   **H** = **H**ydralazine
> *   **M** = **M**ethyldopa
> *   **L** = **L**abetalol
> *   **N** = **N**ifedipine

### Contraindicated and Cautionary Antihypertensive Drugs
Certain drug classes must be absolutely avoided due to proven fetal toxicity. 

*   **ACE Inhibitors and Angiotensin Receptor Blockers (ARBs)**: These are strongly contraindicated. They cause unequivocal adverse fetal effects, including fetal growth retardation, fetal hypotension, [[Acute renal failure|renal failure]], and neonatal death.
*   **Long-term Beta-Blockers (Non-specific)**: While Labetalol is safe, the use of other conventional beta-blockers over a long period requires extreme caution as they have been associated with growth retardation in the fetus.

### Summary Table: Antihypertensives in Pregnancy

| Drug Class | Specific Agents | Status in Pregnancy | Clinical Remarks |
| :--- | :--- | :--- | :--- |
| **Centrally acting sympatholytics** | Methyldopa | **Preferred / Safe** | Extensively documented safety record for fetus; may cause maternal sedation. |
| **Alpha/Beta Blockers** | Labetalol | **Preferred / Safe** | First-line choice in modern practice; controls BP without significantly reducing placental blood flow. |
| **[[Calcium Channel Blockers]]** | Nifedipine | **Preferred / Safe** | Safe oral option; effectively reduces systemic vascular resistance. |
| **Direct Vasodilators** | Hydralazine | **Safe (especially in emergencies)** | Given IV/IM for acute severe hypertension or eclampsia. |
| **ACE Inhibitors & ARBs** | [[Enalapril]], [[Losartan]], etc. | **Absolutely Contraindicated** | Causes severe teratogenic effects, renal agenesis, and fetal toxicity. |
| **Beta Blockers** | Propranolol, Atenolol | **Use with Caution** | Prolonged use is linked to fetal growth retardation. |

### Management of Severe Preeclampsia and Eclampsia
When pregnancy-induced hypertension progresses to severe preeclampsia (with marked blood pressure elevation and end-organ damage) or eclampsia (presence of convulsions), the management strategy shifts toward emergency intervention:

1. **Definitive Treatment:** The ultimate treatment of choice for severe preeclampsia is the termination of the pregnancy by delivery of the baby, provided the fetus is sufficiently mature. 
2. **Pharmacotherapy for Preterm Fetuses:** If the baby is very preterm, hospitalization and aggressive medical management are required to allow for in-utero fetal maturation.
3. **Acute Blood Pressure Control:** Intravenous Labetalol or intravenous Hydralazine are the agents of choice to rapidly but safely lower blood pressure without compromising uteroplacental perfusion.
4. **Seizure Management:** [[Magnesium sulfate]] is the drug of choice to prevent and control the convulsions associated with eclampsia.

### Special Consideration: Hypotension during Regional Anesthesia
Pregnant women undergoing delivery may experience severe [[Postural Hypotension|hypotension]] as a complication of spinal anesthesia or epidural anesthesia. 
*   **Drug of Choice:** **Ephedrine** is the vasopressor of choice in pregnant females. 
*   **Mechanism:** Because it possesses both alpha and beta-adrenergic activity (specifically beta-2 receptors mediating vasodilation), it causes less intense vasospasm of the uterine blood vessels compared to pure alpha-agonists (like [[Vasopressor Agents#Phenylephrine|phenylephrine]] or methoxamine). This maintains uteroplacental perfusion and prevents fetal hypoxia.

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
