---
status: pending
tags: []
subject: Pharmacology
topic: Bronchial Asthma
up: 216
---

# Management of Acute Severe Asthma

### Management of Acute Severe Asthma (Status Asthmaticus)

Status asthmaticus (also known as acute severe asthma) is a life-threatening medical emergency characterized by profound and refractory bronchoconstriction. It is most commonly precipitated by an upper respiratory tract infection and requires immediate hospitalization and intensive pharmacotherapy.

> [!warning] Diagram Alert
> flowchart depicting the step by step management of acute severe asthma

#### 1. Initial Assessment and Monitoring
Continuous and close monitoring is vital to track disease progression and therapeutic response. 
*   **[[Peak expiratory flow rate]] (PEFR)** or **Forced expiratory volume in 1 second (FEV1)**: To assess the degree of airway obstruction.
*   **Arterial blood gases (ABG)**: To monitor for hypoxaemia, hypercarbia, and [[respiratory acidosis]].
*   **Oxygen saturation (SpO2)**: Monitored continuously via pulse oximetry.

#### 2. Oxygen Therapy
*   High-flow humidified **oxygen inhalation** (usually ≥60% concentration) via mask is administered immediately to reverse [[hypoxia]].

#### 3. Bronchodilator Therapy
Rapid reversal of bronchospasm is achieved using a combination of fast-acting agents:
*   **Short-acting β2 agonists (SABA)**: Nebulized **salbutamol** is the primary treatment. It can be given via nebulizer or by a metered-dose inhaler (MDI) with a large volume spacer.
*   **Antimuscarinic agents**: Nebulized **ipratropium bromide** is added to salbutamol. The combination provides superior bronchodilation compared to either drug alone.
*   **Parenteral options**: If the inhaled drugs fail to reach the smaller bronchi due to severe narrowing or mucus plugging, intramuscular or subcutaneous injections of **salbutamol**, **terbutaline**, or **adrenaline** may be administered.

#### 4. Corticosteroids
[[Glucocorticoids]] are the cornerstone of anti-inflammatory therapy and are required to halt the underlying inflammatory cascade, reduce mucosal edema, and upregulate β2 receptors.
*   **Intravenous administration**: Prompt administration of high-dose intravenous **hydrocortisone hemisuccinate** or **methylprednisolone** is critical. The onset of action generally takes up to 6 hours.
*   **Oral transition**: Once the acute crisis is controlled and the patient shows significant clinical improvement, therapy is transitioned to an oral course of **[[prednisolone]]** for 5 to 7 days, which can then be tapered.

#### 5. Additional Pharmacotherapy and Supportive Care
*   **Intravenous magnesium sulfate**: Administered as an adjunct, it possesses smooth muscle relaxing properties and produces a beneficial bronchodilator effect.
*   **Aminophylline**: Intravenous administration of this methylxanthine was once routine but is now strictly reserved for resistant cases due to its narrow therapeutic index, high risk of [[cardiac arrhythmias]], and lack of significant added benefit over modern standard therapy.
*   **Antibiotics**: Intensive empirical antibiotic therapy (e.g., oral **[[amoxicillin]]**) is instituted if a concurrent bacterial chest infection is suspected to be the trigger.
*   **Intravenous fluids**: Normal saline infusion helps correct dehydration and thins out viscid respiratory secretions.
*   **Acid-base correction**: Administration of [[sodium bicarbonate]] or lactate infusion if severe [[metabolic acidosis]] is present.

#### 6. Refractory Cases
*   If the patient shows signs of exhaustion, confusion, or a "silent chest", **[[endotracheal intubation]]** and **mechanical ventilation** must be initiated immediately to prevent fatal respiratory failure.

### Drug Dosage Summary Table

| Drug Class | Specific Agent | Route & Recommended Dosage |
| :--- | :--- | :--- |
| **β2 Agonists** | Salbutamol | **Nebulized:** 2.5–10 mg intermittent inhalations driven by O2<br>**MDI-Spacer:** 4 puffs (100 mcg/puff) every 20 mins x 3<br>**SC/IM:** 0.4 mg |
| **Anticholinergics** | Ipratropium bromide | **Nebulized:** 0.5 mg mixed with salbutamol |
| **Systemic Corticosteroids** | Hydrocortisone hemisuccinate | **IV:** 100–200 mg stat (or 4 mg/kg), followed by 100–200 mg every 4–8 hours (or 3 mg/kg every 6 hours) |
| | Prednisolone | **Oral:** 40–60 mg/day (Transition therapy) |
| **Sympathomimetics** | Adrenaline (1:1000 solution) | **SC:** 0.01 ml/kg (max 0.3 ml) every 20 mins x 3 |
| **[[Methylxanthines]]** | Aminophylline | **IV:** 250–500 mg diluted in 5% glucose solution slowly over 20–30 mins (For resistant cases only) |
| **Antibiotics** | Amoxicillin | **Oral:** 500 mg t.d.s. (If infection is present) |

### Easy to Remember Mnemonic
To easily recall the standard sequence of management for Status Asthmaticus, remember **SHIOM** (Like *Shiva* with an M):
*   **S** – **Salbutamol** (Nebulized)
*   **H** – **[[Hydrocortisone]]** (Intravenous)
*   **I** – **Ipratropium bromide** (Nebulized)
*   **O** – **Oxygen inhalation** (High flow)
*   **M** – **[[Magnesium sulfate]]** (Intravenous, for refractory cases)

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
