---
status: pending
tags: []
subject: Pharmacology
topic: Chronic Obstructive Lung Disease
up: 224
---

# Treatment of COPD

# Management of Chronic Obstructive Pulmonary Disease ([[Chronic Bronchitis|COPD]])

Chronic Obstructive Pulmonary Disease (COPD) is a major respiratory disorder characterized by irreversible airflow limitation and chronic inflammation. The goal of drug therapy is to relieve symptoms of breathlessness, improve exercise tolerance, and prevent recurrent exacerbations. Management involves a combination of lifestyle modifications and [[Dermatomyositis#Pharmacotherapy|pharmacotherapy]].

> [!warning] Diagram Alert
> Stepwise treatment algorithm for COPD management based on disease severity and exacerbation frequency

### 1. [[Bronchodilators]]
Bronchodilators are the primary and most essential medications used for the symptomatic management of COPD. They are preferentially delivered via the inhaled route to target affected tissues directly and minimize systemic adverse effects. 

**A. Antimuscarinic Agents (Cholinergic Antagonists)**
These agents block the bronchoconstricting effects of [[acetylcholine]] and are central to COPD management.
*   **Short-Acting Muscarinic Antagonists (SAMA):** Ipratropium bromide is used for quick symptom relief.
*   **Long-Acting Muscarinic Antagonists (LAMA):** Agents like Tiotropium, Umeclidinium, and Revefenacin are used for maintenance therapy. Tiotropium is recognized as the drug of choice for baseline COPD management. 

**B. Beta-2 Adrenergic Agonists**
These agents relax bronchial smooth muscle by stimulating beta-2 receptors.
*   **Short-Acting Beta Agonists (SABA):** Salbutamol (albuterol) and Terbutaline are utilized as rescue relievers during acute episodes.
*   **Long-Acting Beta Agonists (LABA):** Agents like Formoterol and Salmeterol are used for long-term maintenance and are frequently combined with LAMA or Inhaled Corticosteroids.

### 2. Corticosteroids
Unlike in [[bronchial asthma]], corticosteroids have limited efficacy as a monotherapy in COPD because they do not significantly alter the underlying inflammatory disease progression or reduce mortality. 
*   **Mechanism of Resistance:** Patients with COPD exhibit corticosteroid resistance linked to the impaired activity of histone deacetylase 2 (HDAC2) resulting from severe [[oxidative stress]].
*   **Indications:** Inhaled Corticosteroids (ICS) are reserved for patients with severe disease who experience frequent exacerbations (≥2 severe exacerbations/year) and have elevated blood eosinophils (>300 cells/μL). 
*   **Administration:** It is highly convenient and effective to administer ICS as part of a triple fixed-dose inhaler therapy (ICS + LABA + LAMA). If patients lack frequent exacerbations and eosinophilia, ICS can be safely withdrawn.

### 3. Phosphodiesterase Inhibitors
These agents act by inhibiting the degradation of [[cyclic AMP]] ([[Adenylyl Cyclase-cAMP System|cAMP]]), leading to bronchodilation and suppression of inflammatory mediator release.

*   **Roflumilast:** A selective oral Phosphodiesterase 4 inhibitor (PDE4 inhibitor). It is converted in the liver by CYP3A4 and CYP1A2 to its active metabolite, roflumilast N-oxide. It is indicated as an add-on therapy for severe COPD associated with chronic bronchitis and frequent exacerbations that are refractory to triple inhaled therapy. It reduces exacerbations by ~20% but has little effect on lung function or symptoms. 
    *   *Adverse Effects:* [[Acute Diarrhoeal Diseases|Diarrhea]], weight loss, and psychiatric disturbances.
*   **Ensifentrine:** A newer dual PDE3 inhibitor and PDE4 inhibitor.
*   **Theophylline:** An older, non-selective, and weak PDE inhibitor. It is a methylxanthine primarily used as an alternative oral bronchodilator but is limited by a narrow therapeutic index and significant toxicities. 

### 4. Management of COPD with Comorbidities
Many patients with COPD have concomitant cardiovascular diseases. 
*   In patients with [[ischemic heart disease]] or [[angina pectoris]] combined with COPD, beta-blockers must be used with extreme caution or avoided to prevent drug-induced bronchospasm.
*   Instead, [[Calcium channel blockers]] (CCB) or long-acting nitrates are the preferred antianginal agents in these patients.

### Summary of First-Line and Add-on Therapies

| Drug Class | Examples | Clinical Utility in COPD |
| :--- | :--- | :--- |
| **LAMA** | Tiotropium, Umeclidinium | Primary maintenance therapy; reduces hyperinflation and exacerbations. |
| **LABA** | Salmeterol, Formoterol | Maintenance therapy; often combined with LAMA. |
| **SABA / SAMA** | Salbutamol, Ipratropium bromide | Rescue therapy for acute breathlessness. |
| **ICS** | Fluticasone, Budesonide | Add-on for frequent exacerbators with high [[Neutrophil Structure and Function\|eosinophils]]. |
| **PDE4 Inhibitors** | Roflumilast | Oral add-on for severe chronic bronchitis phenotypes with refractory exacerbations. |

> **Mnemonic for COPD Management:**
> **C** - Corticosteroids (ICS for frequent exacerbators)
> **O** - [[Oxygen therapy]] (for chronic hypoxemia)
> **P** - Phosphodiesterase inhibitors (Roflumilast)
> **D** - Dilators (LAMA and LABA are the core therapies)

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
