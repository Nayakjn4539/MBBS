---
status: pending
tags: []
subject: Pharmacology
topic: Adrenergic Drugs
up: 95
---


# Cardiac Stimulants (Adrenergic Drugs)

### Overview and Mechanism of Action
Cardiac stimulants belonging to the class of sympathomimetics or adrenergic agonists primarily exert their effects by targeting and activating the beta-1 adrenergic receptors located in the myocardium, sinoatrial node (SA node), and atrioventricular node (AV node). 

The cellular mechanism involves a classic G-protein coupled cascade:
1. The drug binds to the beta-1 receptor (a $G_s$-coupled receptor).
2. This activates the enzyme adenylyl cyclase, converting [[Adenosine Triphosphate|ATP]] to [[cyclic AMP]] (cAMP).
3. Elevated [[Adenylyl Cyclase-cAMP System|cAMP]] levels activate protein kinase A (PKA).
4. PKA phosphorylates specific [[Methods of Transport Across cell Membrane|calcium channels]] (like L-type $Ca^{2+}$ channels), promoting an influx of extracellular [[calcium]] into the myocyte.
5. Increased intracellular calcium enhances the binding of [[actin]] and [[myosin]], leading to a powerful contraction.

> [!warning] Diagram Alert
> Flowchart illustrating the Gs-cAMP-PKA signal transduction pathway leading to increased intracellular calcium and subsequent cardiac muscle contraction

**Key Cardiac Effects:**
*   **Positive Inotropic Effect:** Increased force of myocardial contraction.
*   **Positive Chronotropic Effect:** Increased heart rate via SA node stimulation.
*   **Positive Dromotropic Effect:** Increased conduction velocity through the AV node.
*   **Positive Bathmotropic Effect:** Increased automaticity and excitability of cardiac tissue.

---

### Major Adrenergic Cardiac Stimulants

#### 1. Adrenaline ([[Epinephrine]])
*   **Receptor Profile:** Potent agonist at $\alpha_1$, $\alpha_2$, $\beta_1$, $\beta_2$, and $\beta_3$ receptors.
*   **Cardiovascular Effects:** Powerfully stimulates the heart ($\beta_1$), increasing [[cardiac output]], heart rate, and myocardial work. In low doses, it lowers diastolic blood pressure due to $\beta_2$-mediated vasodilation; in high doses, it causes $\alpha_1$-mediated vasoconstriction.
*   **Clinical Uses:** Drug of choice for [[cardiac arrest]] (ventricular fibrillation, asystole) and anaphylactic shock.

#### 2. [[Dopamine Precursor - Levodopa|Dopamine]]
*   **Receptor Profile:** Endogenous catecholamine with highly dose-dependent receptor affinities.
*   **Dose-Dependent Actions:**
    *   *Low Dose (1-2 mcg/kg/min):* Stimulates specific D1 receptors, causing renal vasodilation and increased glomerular filtration rate (diuresis).
    *   *Moderate Dose (2-10 mcg/kg/min):* Directly stimulates cardiac beta-1 receptors, providing a strong positive inotropic effect to increase cardiac output.
    *   *High Dose (>10 mcg/kg/min):* Stimulates alpha-1 receptors, leading to generalized vasoconstriction and increased [[blood pressure]].
*   **Clinical Uses:** [[Cardiogenic shock]], [[septic shock]], and severe [[Heart failure|congestive heart failure]] accompanied by oliguria.

#### 3. Dobutamine
*   **Receptor Profile:** A synthetic catecholamine that is a relatively selective beta-1 agonist. 
*   **Cardiovascular Effects:** Prominent inotropic effect (increases contractility) with comparatively less chronotropic effect (less tachycardia) than other agents. It does not significantly increase peripheral vascular resistance.
*   **Clinical Uses:** Short-term management of acute decompensated heart failure and cardiogenic shock (often following [[Myocardial Infarction)|myocardial infarction]] or cardiac surgery).

#### 4. Isoprenaline (Isoproterenol)
*   **Receptor Profile:** A non-selective beta agonist (activates both $\beta_1$ and $\beta_2$ receptors) with virtually no $\alpha$ activity.
*   **Cardiovascular Effects:** Markedly increases cardiac output while simultaneously causing peripheral vasodilation (lowering mean arterial pressure). 
*   **Clinical Uses:** Emergency stimulation of heart rate in cases of severe [[bradycardia]] or complete heart block, and occasionally for torsades de pointes.

---

### Mnemonic for Cardiac Stimulants
To remember the primary adrenergic cardiac stimulants, use the mnemonic **I DAD**:
*   **I** – Isoprenaline
*   **D** – Dobutamine
*   **A** – Adrenaline
*   **D** – Dopamine

---

### Comparison of Adrenergic Cardiac Stimulants

| Drug | Primary Receptors Stimulated | Key Cardiovascular Effects | Primary Clinical Indication |
| :--- | :--- | :--- | :--- |
| **Adrenaline** | $\alpha_1$, $\alpha_2$, $\beta_1$, $\beta_2$, $\beta_3$ | Massive increase in HR and contractility; mixed vascular effects | Cardiac arrest, [[Anaphylaxis]] |
| **Dopamine** | D1, $\beta_1$, $\alpha_1$ (Dose-dependent) | Increased renal blood flow (low); increased contractility (moderate); vasoconstriction (high) | [[Shock]] with oliguria |
| **Dobutamine** | $\beta_1$ (primarily) | Increased contractility without major heart rate or BP spikes | Acute Heart failure |
| **Isoprenaline** | $\beta_1$, $\beta_2$ | Increased HR and contractility, severe vasodilation | Severe Bradycardia, Heart block |

---

### Adverse Effects & Contraindications

While highly effective in emergency settings, these drugs carry significant risks due to their stimulatory nature:

*   **[[Cardiac Arrhythmias]]:** Overstimulation of the pacemaker cells can precipitate [[Abnormal Sinus Rhythms#Sinus Tachycardia|sinus tachycardia]], ventricular premature beats, or even fatal ventricular fibrillation.
*   **Increased Myocardial Oxygen Demand:** By increasing heart rate and contractility, these drugs force the heart to consume more oxygen. In patients with underlying coronary artery disease, this can trigger or worsen [[angina pectoris]] or myocardial ischemia.
*   **Tachyphylaxis and Receptor Downregulation:** Continuous long-term infusion leads to desensitization of beta receptors, diminishing the drug's efficacy.
*   **Contraindications:** 
    *   Hypertrophic obstructive cardiomyopathy (HOCM): Increased contractility worsens the left ventricular outflow tract obstruction.
    *   Should be used with extreme caution in uncorrected hypovolemia; fluids must be restored before using pressors.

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
