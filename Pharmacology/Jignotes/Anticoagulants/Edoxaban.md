---
status: pending
tags: []
subject: Pharmacology
topic: Anticoagulants
up: 694
---

# Edoxaban

### Overview
Edoxaban is a novel Direct oral anticoagulant (DOAC) belonging to the class of selective, reversible Direct Factor Xa inhibitors. It is utilized extensively as an alternative to traditional [[Vitamin K antagonists]] (like Warfarin) because it offers a predictable pharmacokinetic profile and does not require routine laboratory monitoring of coagulation parameters.

### Mechanism of Action
* **Target:** Edoxaban directly and selectively inhibits [[Coagulation Cascade)|Factor Xa]] (both free and clot-bound) in the coagulation cascade.
* **Pathway Interruption:** By inhibiting Factor Xa, it prevents the cleavage of prothrombin (Factor II) to [[Direct Thrombin Inhibitors|thrombin]] (Factor IIa).
* **End Result:** The reduction in thrombin generation halts the conversion of [[fibrinogen]] to fibrin, thereby preventing thrombus formation and blood clot stabilization.

> [!warning] Diagram Alert
> Coagulation cascade highlighting the specific site of Factor Xa inhibition by Edoxaban and the subsequent prevention of thrombin and fibrin formation

### Clinical Indications
Edoxaban is primarily prescribed for the prevention and treatment of [[Puerperal Emergencies#Thromboembolic Disorders|thromboembolic disorders]]. 

| Indication | Description |
| :--- | :--- |
| **Nonvalvular Atrial Fibrillation (NVAF)** | Prevention of [[Stroke and Rheumatic Heart Disease\|stroke]] and systemic embolism in adult patients. |
| **[[Deep Vein Thrombosis]] (DVT)** | Treatment of acute DVT and prevention of recurrent [[venous thromboembolism]] (VTE). |
| **Pulmonary Embolism (PE)** | Treatment of acute PE and long-term prophylaxis against recurrent events. |
| **Postoperative Prophylaxis** | Prevention of VTE following major orthopedic surgery (e.g., knee replacement, hip replacement). |

### Pharmacokinetics and Administration
* **Route:** Oral administration.
* **Onset of Action:** Rapid absorption with peak plasma concentrations reached within 1-2 hours.
* **Monitoring:** Does *not* require routine International Normalized Ratio (INR) monitoring, which is a significant clinical advantage over Warfarin.
* **Elimination:** Cleared via both renal and non-renal pathways. Dosage adjustments are strictly required in patients with renal impairment (based on creatinine clearance).
* **Drug Interactions:** Substrate of the P-glycoprotein (P-gp) efflux transporter. Co-administration with strong P-gp inhibitors (e.g., Verapamil, Pharmacology/Jignotes/Cvs-Antiarrythmic Drugs/Quinidine, Macrolides) or inducers (e.g., [[Rifampin]]) can alter its plasma levels. 

### Adverse Effects
1. **Bleeding:** The most common and serious adverse effect. It ranges from minor mucosal bleeding to severe, life-threatening intracranial hemorrhage or gastrointestinal hemorrhage.
2. **[[Definition and Classification of Anemia|Anaemia]]:** Often secondary to occult or chronic blood loss.
3. **Gastrointestinal upset:** Including nausea and dyspepsia.
4. **Rash and elevated liver enzymes** (less common).

### Reversal Agent / Antidote
In the event of life-threatening bleeding or the need for emergency surgery, the anticoagulant effect of Edoxaban (and other Factor Xa inhibitors) can be specifically reversed.
* **Specific Antidote:** **Andexanet alfa** 
* **Mechanism:** It acts as a decoy receptor that binds and sequesters the Factor Xa inhibitors, effectively neutralizing their anticoagulant activity in the bloodstream. 
* **General Measures:** If the specific antidote is unavailable, supportive care, mechanical compression, and administration of Prothrombin Complex Concentrate (PCC) or [[Blood|Fresh Frozen Plasma]] (FFP) may be utilized.

### Mnemonics for Factor Xa Inhibitors
> **"Xa-BAN" = BANS Factor Xa**
> Look at the suffix of the drug names: Edo**xaban**, Rivasro**xaban**, Api**xaban**. 
> The **"xa"** stands for Factor Xa, and **"ban"** means to block or inhibit. They literally "BAN Xa"!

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
