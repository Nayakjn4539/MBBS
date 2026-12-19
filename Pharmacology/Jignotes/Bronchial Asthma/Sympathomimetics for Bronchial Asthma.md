---
status: pending
tags: []
subject: Pharmacology
topic: Bronchial Asthma
up: 211
---

# Sympathomimetics for Bronchial Asthma

Sympathomimetics, predominantly $\beta$2-adrenergic agonists, are the most effective and widely used [[bronchodilators]] for the management of bronchial asthma. They mimic the actions of endogenous [[catecholamines]] to relieve reversible airway obstruction.

#### Mechanism of Action
> [!warning] Diagram Alert
> mechanism of action of beta-2 agonists in bronchial smooth muscle
The primary therapeutic effect in [[asthma]] is achieved through the activation of specific receptors in the respiratory tract:
*   **Smooth Muscle Relaxation:** Drugs bind to and stimulate $\beta$2 receptors on the bronchial smooth muscle cell membrane. This activates the enzyme adenylyl cyclase via stimulatory G-proteins ($G_s$), leading to increased intracellular [[Adenylyl Cyclase-cAMP System|cAMP]] (cyclic adenosine monophosphate). Elevated cAMP causes a decrease in intracellular calcium, resulting in profound bronchodilation.
*   **Mast Cell Stabilization:** Stimulation of $\beta$2 receptors on mast cells inhibits the degranulation and release of [[Type I Hypersensitivity Reaction#Inflammatory Mediators|inflammatory mediators]] (e.g., [[histamine]], [[leukotrienes]]). However, this effect may diminish over time due to rapid receptor desensitization.
*   **Mucociliary Clearance:** Enhances the function of the mucociliary escalator, aiding in the clearance of respiratory secretions.

#### Classification of Sympathomimetics in Asthma

Sympathomimetics are broadly classified based on their receptor selectivity and duration of action. 

| Category | Drug Examples | Clinical Role & Characteristics |
| :--- | :--- | :--- |
| **Non-Selective Sympathomimetics** | [[Epinephrine]] (Adrenaline), Isoproterenol, Ephedrine | Stimulate both $\alpha$ and $\beta$ ($\beta$1, $\beta$2) receptors. Have largely been replaced by selective agents due to severe systemic side effects (e.g., [[cardiac arrhythmias]], [[Systemic hypertension\|hypertension]]). Epinephrine is reserved for life-threatening [[anaphylaxis]] and severe status asthmaticus. |
| **Short-Acting $\beta$2 Agonists (SABAs)** | Salbutamol (Albuterol), Terbutaline, Levalbuterol, Pirbuterol | Serve as **relievers** or **rescue inhalers**. Fast onset of action (1–5 minutes); duration is short (3–6 hours). Used for acute bronchospasm and prevention of exercise-induced asthma. |
| **Long-Acting $\beta$2 Agonists (LABAs)** | Salmeterol, Formoterol, Arformoterol | Serve as **controllers** or **maintenance therapy**. High lipid solubility allows them to reside in the cell membrane. Duration of action is >12 hours. Used for chronic prevention of asthma attacks, particularly nocturnal symptoms. |
| **Ultra-LABAs** | Vilanterol, Indacaterol, Olodaterol | Once-daily dosing (duration >24 hours). Primarily approved for chronic obstructive pulmonary disease ([[Chronic Bronchitis\|COPD]]), though sometimes used in combination therapy for severe asthma. |

> **Mnemonic for SABAs:** **SALT**
> **S**albutamol, **A**lbuterol (same as Salbutamol), **L**evalbuterol, **T**erbutaline.

#### Routes of Administration
*   **Inhalational Route (Preferred):** Utilizing metered-dose inhalers (MDIs), dry powder inhalers (DPIs), or nebulizers. Delivers the drug directly to the site of action, providing rapid relief while drastically minimizing systemic absorption and adverse effects.
*   **Oral Route:** Tablets or syrups (e.g., oral salbutamol). Action is slower and systemic adverse effects are much more common. Used mainly in young children who cannot coordinate inhaler devices or for nocturnal symptoms (sustained-release formulations).
*   **Parenteral Route:** Subcutaneous (SC), Intramuscular (IM), or Intravenous (IV) injections are reserved strictly for severe, refractory acute asthma exacerbations (e.g., SC terbutaline or IV epinephrine).

#### Clinical Guidelines & Important Caveats
*   **SABAs** are the drug of choice for the rapid reversal of acute asthma exacerbations.
*   **LABAs** should **NEVER** be used as monotherapy in asthma due to an increased risk of severe asthma exacerbations and asthma-related death. They must **always** be prescribed in a fixed-dose combination with an inhaled corticosteroid (ICS).
*   **Formoterol** has a rapid onset of action (similar to SABAs) but a long duration of action. Because of this unique property, it is increasingly being used alongside an ICS (like budesonide) as both maintenance AND reliever therapy.

#### Adverse Effects
Because modern agents are highly selective for $\beta$2 receptors and are administered via inhalation, adverse effects are generally mild. However, at high doses or with systemic administration, the selectivity is lost, leading to:

*   **Skeletal Muscle Tremors:** The most common side effect. Caused by the stimulation of $\beta$2 receptors in skeletal muscle, leading to enhanced muscle spindle firing.
*   **[[Tachycardia]] and Palpitations:** Can occur as a reflex response to $\beta$2-mediated peripheral vasodilation or through direct stimulation of cardiac [[$\beta$1 receptors]] at higher doses.
*   **[[Hypokalemia]]:** Due to direct stimulation of the Na+/K+ ATPase pump, which drives extracellular potassium into the cells.
*   **[[Diabetes Mellitus|Hyperglycemia]]:** Increased hepatic [[glycogenolysis]] via $\beta$2 receptor activation. 
*   **Tolerance:** Continuous, excessive use of $\beta$2 agonists can lead to receptor downregulation and desensitization (loss of efficacy over time). Concurrent use of [[Topical and Systemic Corticosteroids|corticosteroids]] helps prevent this downregulation.

> **Mnemonic for $\beta$2 Agonist Adverse Effects:** The **3 T**s and **2 H**s
> **T**remor (most common)
> **T**achycardia
> **T**olerance 
> **H**ypokalemia
> **H**yperglycemia

#### Drug Interactions
*   **[[Methylxanthines]] (e.g., Theophylline):** Enhance the bronchodilator effect but strongly potentiate cardiovascular toxicity (arrhythmias) and hypokalemia.
*   **$\beta$-adrenergic blockers (e.g., Propranolol):** Competitively antagonize the effects of $\beta$2 agonists and can precipitate severe, life-threatening bronchospasm in asthmatic patients.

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
