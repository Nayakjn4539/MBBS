---
status: pending
tags: []
subject: Pharmacology
topic: Adrenergic Drugs
up: 93
---
# Beta-Adrenergic Agonists

### Overview of Beta-Adrenoceptors
Beta-adrenoceptors are [[G-protein coupled receptors]] that primarily activate adenylyl cyclase, leading to an increase in intracellular [[cyclic AMP]] (cAMP) levels. 

*   **Beta-1 Receptors ($\beta_1$)**: Predominantly located in the [[heart]]. Stimulation leads to an increase in heart rate (positive chronotropy), force of contraction (positive inotropy), and conduction velocity (positive dromotropy).
*   **Beta-2 Receptors ($\beta_2$)**: Predominantly located in smooth muscle. Stimulation leads to relaxation of bronchial smooth muscle, vascular smooth muscle, the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]], and the [[uterus]].
*   **Beta-3 Receptors ($\beta_3$)**: Located in adipose tissue and the [[urinary bladder]]. Stimulation promotes [[lipolysis]] and relaxation of the detrusor muscle.

> *Mnemonic:* **"1 Heart, 2 Lungs"** – You have 1 heart ($\beta_1$ primarily controls heart rate and contractility) and 2 lungs ($\beta_2$ primarily controls bronchodilation).

---

### Classification of Beta-Adrenergic Agonists

#### Nonselective Beta-Agonists
These agents stimulate both $\beta_1$ and $\beta_2$ receptors without significant selectivity.
*   **Isoprenaline (Isoproterenol)**: 
    *   **Mechanism**: A potent synthetic nonselective $\beta_1$ and $\beta_2$ agonist with very low affinity for $\alpha$-receptors. 
    *   **Effects**: Increases [[cardiac output]] via $\beta_1$ stimulation and causes marked vasodilation via $\beta_2$ stimulation, leading to a drop in diastolic blood pressure and decreased peripheral vascular resistance. It also causes prominent bronchodilation.
    *   **Therapeutic Uses**: Historically utilized as a cardiac stimulant in cases of heart block or [[cardiac arrest]]. 

#### Selective Beta-1 Agonists
*   **Dobutamine**:
    *   **Mechanism**: A relatively selective $\beta_1$-agonist. 
    *   **Effects**: Produces a prominent positive inotropic effect (increasing myocardial contractility) with less pronounced effects on heart rate compared to isoprenaline. 
    *   **Therapeutic Uses**: Administered via continuous intravenous infusion for the short-term management of [[cardiogenic shock]], severe heart failure, and acute myocardial infarction. It is also utilized pharmacologically in performing stress echocardiography.

#### Selective Beta-2 Agonists
These drugs are primarily utilized for their smooth muscle relaxant properties, particularly in the respiratory tract and the uterus.

**1. Bronchodilators**
Used extensively in the management of [[bronchial asthma]] and chronic obstructive pulmonary disease ([[Chronic Bronchitis|COPD]]).
*   **Short-Acting Beta-Agonists (SABA)**: 
    *   *Agents*: **Salbutamol (Albuterol)**, **Terbutaline**, **Pirbuterol**.
    *   *Use*: Act as rapid "relievers" to reverse bronchospasm during an acute asthmatic attack. 
*   **Long-Acting Beta-Agonists (LABA)**:
    *   *Agents*: **Salmeterol**, **Formoterol**, **Carmoterol**.
    *   *Use*: Serve as "controllers" for the long-term maintenance and prophylaxis of [[asthma]] and COPD. They are frequently combined with inhaled corticosteroids.

**2. Uterine Relaxants (Tocolytics)**
*   *Agents*: **Ritodrine**, **Salbutamol**, **Terbutaline**.
*   *Use*: Used to suppress premature labor by relaxing the pregnant uterus via $\beta_2$ receptor stimulation.

**Adverse Effects of Beta-2 Agonists**
*   **Skeletal muscle tremors**: The most common and dose-limiting side effect, resulting from $\beta_2$ stimulation in skeletal muscle.
*   **Palpitations and [[Tachycardia]]**: Arise due to direct stimulation of cardiac $\beta_1$ receptors at higher doses or as a reflex tachycardia secondary to peripheral vasodilation.
*   **[[Hypokalemia]]**: Beta-2 stimulation drives potassium into cells.
*   **Nervousness and restlessness**.

#### Selective Beta-3 Agonists
*   **[[Mirabegron]]** (and **Vibegron**):
    *   **Mechanism**: Selectively activates $\beta_3$ receptors in the urinary bladder.
    *   **Effects**: Causes relaxation of the detrusor muscle, increasing bladder capacity without interfering with the normal voiding process.
    *   **Therapeutic Uses**: Approved for the treatment of overactive bladder syndrome associated with urge incontinence, urinary urgency, and urinary frequency.

---

### Summary Table: Beta-Adrenergic Agonists

| Drug Class | Prototype Drugs | Primary Target | Major Clinical Indications |
|---|---|---|---|
| **Nonselective $\beta$-Agonists** | Isoprenaline | $\beta_1$, $\beta_2$ | Cardiac arrest, Heart block |
| **Selective $\beta_1$-Agonists** | Dobutamine | $\beta_1$ | Cardiogenic shock, Acute heart failure |
| **Selective $\beta_2$-Agonists** | Salbutamol, Formoterol, Ritodrine | $\beta_2$ | Bronchial asthma, COPD, Premature labor |
| **Selective $\beta_3$-Agonists** | Mirabegron | $\beta_3$ | Overactive bladder, Urge incontinence |

> [!warning] Diagram Alert
> Flowchart classifying Beta-Adrenergic Agonists into nonselective, beta-1 selective, beta-2 selective, and beta-3 selective categories with their respective prototype drugs and primary clinical indications.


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
