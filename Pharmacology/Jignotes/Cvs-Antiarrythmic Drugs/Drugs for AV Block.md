---
status: pending
tags: []
subject: Pharmacology
topic: Cvs-Antiarrythmic Drugs
up: 603
---

# Drugs for AV Block

[[Atrioventricular block]] (AV block) is a cardiac arrhythmia characterized by impaired or delayed electrical conduction from the atria to the ventricles through the AV node. Pharmacological management is typically reserved for acute, symptomatic cases, while definitive and long-term treatment often requires electrical pacing. 

#### 1. First-Line Therapy
* **[[Atropine]]**
  * **Status:** **Drug of Choice (DOC)** for the acute reversal of [[Abnormal Sinus Rhythms#Sinus Bradycardia|sinus bradycardia]] and symptomatic AV block. 
  * **Mechanism:** It is an antimuscarinic agent (anticholinergic) that blocks parasympathetic vagal tone at the SA node and AV node. Removing this inhibitory tone leads to an increase in heart rate (positive chronotropy) and improved AV nodal conduction (positive dromotropy).
  * **Dosage Note:** The maximum recommended dose in adults is 3 mg.
  * **Clinical Use:** Highly effective in reversing acute blocks, such as those occurring during an evolving [[Myocardial Infarction)|myocardial infarction]] (MI) associated with heightened vagal activity.

#### 2. Sympathomimetic Agents
When Atropine is ineffective or in specific populations, adrenergic agonists are utilized to stimulate the heart directly.
* **[[Epinephrine]] (Adrenaline)**
  * **Mechanism:** A direct-acting, non-selective adrenergic agonist ($\alpha_1$, $\alpha_2$, $\beta_1$, $\beta_2$, $\beta_3$). It robustly stimulates **$\beta_1$ receptors** in the heart, producing powerful positive chronotropic, inotropic, and dromotropic effects.
  * **Clinical Use:** Indicated for complete heart block and [[cardiac arrest]]. It is also the preferred agent for managing [[bradycardia]] and AV block in pediatric patients.
* **Isoprenaline (Isoproterenol)**
  * **Mechanism:** A non-selective **$\beta$-adrenergic agonist** ($\beta_1$ and $\beta_2$). It provides potent cardiac stimulation, thereby increasing the rate of impulse generation and drastically accelerating AV conduction.
  * **Precaution:** It must be used with extreme caution or avoided in patients with ischaemic heart disease (IHD). The marked [[tachycardia]] it induces drastically increases myocardial oxygen demand, which can precipitate or worsen cardiac ischemia.

#### 3. Definitive / Non-Pharmacological Management
* **Electrical Pacing:** For high-degree blocks (e.g., Mobitz Type II or Third-Degree/Complete AV block) or any blocks refractory to pharmacological treatment, **temporary or permanent electrical pacing** is the definitive standard of care.

#### Drugs to STRICTLY AVOID in AV Block
Several classes of antiarrhythmic and cardiovascular drugs possess negative dromotropic effects (suppress AV nodal conduction). They are **contraindicated** in patients with pre-existing AV block, as they can precipitate complete heart block, severe bradycardia, or asystole:
* **Beta-blockers** (e.g., propranolol, metoprolol, atenolol)
* **Non-dihydropyridine [[Calcium Channel Blockers]]** (e.g., verapamil, diltiazem)
* **[[Digoxin]]** (Increases vagal tone and directly depresses the AV node)
* **Amiodarone**

*Clinical Warning:* Co-administration of beta-blockers with verapamil or diltiazem carries a severe risk of causing a total conduction block and should be avoided.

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
