---
status: pending
tags: []
subject: Pharmacology
topic: Cvs-Antianginal Drugs
up: 617
---

# Drug Combinations in Angina

### Rational Basis for Combination Therapy
Monotherapy is often insufficient for controlling chronic stable angina, necessitating double or triple therapy to optimally balance the cardiac oxygen supply and demand equation. Combination therapy is designed to maximize therapeutic benefits (increasing coronary blood flow and reducing myocardial oxygen demand) while using the secondary actions of one drug to neutralize the reflex adverse effects induced by another.

### Beneficial and Recommended Combinations

**1. Beta-Adrenergic Blockers + Organic Nitrates**
*   *Mechanism of Synergy:*
    *   Organic nitrates cause venodilation, which decreases preload, but they trigger reflex tachycardia and increased myocardial contractility, which undesirably increases myocardial oxygen demand.
    *   Co-administered beta-blockers block these baroreceptor-mediated reflex increases in heart rate and contractility.
    *   Conversely, beta-blockers decrease heart rate, which prolongs diastole and leads to an increase in left ventricular end-diastolic volume (LVEDV) and wall tension. 
    *   Organic nitrates offset this by increasing venous capacitance, thereby attenuating the increase in LVEDV associated with β-blockade.
    *   Nitrates also alleviate the increase in coronary vascular resistance that can be associated with β-receptor blockade.

**2. Beta-Adrenergic Blockers + Dihydropyridine Calcium Channel Blockers**
*   *Common Agents:* Amlodipine, Nifedipine, or Felodipine combined with Metoprolol or Atenolol.
*   *Mechanism of Synergy:*
    *   Concurrent therapy with a dihydropyridine and a β-blocker is more effective for exertional angina than either agent alone.
    *   Dihydropyridine calcium channel blockers are potent peripheral vasodilators that decrease afterload but routinely provoke reflex tachycardia.
    *   Adding a β-blocker suppresses this reflex tachycardia.
    *   Because dihydropyridines do not delay atrioventricular node conduction (AV conduction), they do not compound the negative dromotropic effects of β-blockers, making this an attractive and safe pairing.

**3. Organic Nitrates + [[Calcium Channel Blockers]]**
*   *Mechanism of Synergy:*
    *   Combined use enhances the therapeutic anti-ischemic effects of both classes while minimizing overall adverse effects.
    *   Both provide potent vasodilation, beneficial in both stable angina and vasospastic angina.

### Combinations with Metabolic Modulators
*   **[[Ranolazine]] and [[Trimetazidine]]** have direct cellular effects on the myocardium without significantly altering major hemodynamic parameters (blood pressure or heart rate). 
*   Therefore, they can be safely added to β-blockers, CCBs, or nitrates when angina is inadequately controlled by first-line drugs.

### Contraindicated or Dangerous Combinations

**1. Beta-Adrenergic Blockers + Non-dihydropyridine Calcium Channel Blockers**
*   *Agents involved:* Verapamil and Diltiazem.
*   *Reason for contraindication:* Both classes strongly depress the sinoatrial node, delay AV node conduction, and possess negative inotropic effects.
*   *Clinical Consequence:* Concurrent administration is contraindicated due to a high risk of producing [[atrioventricular block]] (AV block), severe bradycardia, and decreased left ventricular function resulting in [[heart failure]].

**2. Organic Nitrates + [[Phosphodiesterase Type 5 Inhibitors]] (PDE-5 Inhibitors)**
*   *Agents involved:* Sildenafil, Tadalafil, Vardenafil.
*   *Reason for contraindication:* Nitrates increase the production of cyclic guanosine monophosphate (cGMP), while PDE-5 inhibitors prevent its breakdown.
*   *Clinical Consequence:* The combination produces a massive, synergistic accumulation of cGMP, which potentiates vasodilator effects and can precipitate unsafe, life-threatening [[Postural Hypotension|hypotension]].

> [!warning] Diagram Alert
> Flowchart demonstrating the specific physiological reflex pathways activated by Nitrates and Dihydropyridines, mapping exactly where Beta-blockers intersect these pathways to achieve synergistic antianginal efficacy and neutralize side effects

### Hemodynamic Effects of Combination Therapy (Nitrates + CCB)

| Parameter | Organic Nitrates | Calcium Channel Blockers | Combined Efficacy |
| :--- | :--- | :--- | :--- |
| **Heart Rate** | Increased | Decreased | Decreased or unchanged |
| **Myocardial Contractility** | Increased | Decreased | Unchanged (±) |
| **Arterial Pressure** | Decreased | Decreased | Markedly decreased (↓↓) |
| **Preload** | Markedly decreased | Unchanged (±) | Markedly decreased (↓↓) |
| **Afterload** | Decreased | Markedly decreased | Markedly decreased (↓↓) |
| **End-Diastolic Volume** | Decreased | Increased | Decreased or unchanged |
| **Ejection Time** | Decreased | Increased | Unchanged (±) |
| **Coronary Blood Flow** | Increased | Increased | Markedly increased (↑↑) |
| **Myocardial Wall Tension**| Decreased | Decreased | Markedly decreased (↓↓) |

### Mnemonic for Dangerous Combinations in Angina
**N**ever **P**rescribe **B**oth **V**ery **D**angerous!
*   **N**itrates + **P**DE-5 inhibitors
*   **B**eta-blockers + **V**erapamil / **D**iltiazem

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
