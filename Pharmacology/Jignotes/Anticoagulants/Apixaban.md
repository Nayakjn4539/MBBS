---
status: pending
tags: []
subject: Pharmacology
topic: Anticoagulants
up: 693
---

# Apixaban

#### Drug Class
* **Class:** Direct oral anticoagulant (DOAC).
* **Subclass:** Factor Xa inhibitor.

#### Mechanism of Action
* **Target:** Acts as a highly selective, reversible, and direct inhibitor of free and clot-bound **factor Xa**.
* **Coagulation Cascade Effect:** By inhibiting factor Xa, apixaban prevents the conversion of **prothrombin** to **[[Direct Thrombin Inhibitors\|thrombin]]**. Without thrombin, the final common pathway is halted, thereby preventing the conversion of [[fibrinogen]] to [[Coagulation Cascade)|fibrin]] and effectively inhibiting thrombus formation.

#### Pharmacokinetics and Administration
* **Route:** Administered orally.
* **Monitoring:** Administered in fixed, standard doses **without the need for routine laboratory monitoring** of its anticoagulant effects. This provides a major clinical and lifestyle advantage over older oral anticoagulants like [[Warfarin Sodium|warfarin]].

#### Therapeutic Uses
Apixaban is widely used for the prevention and treatment of various thrombotic conditions:
* **[[Atrial Fibrillation]]:** Drug of choice (DOC) for the prophylaxis of [[Stroke and Rheumatic Heart Disease|stroke]] and systemic embolism in patients with **non-valvular atrial fibrillation** (native valve). It is proven to be more effective than [[antiplatelet drugs]] in these cases.
* **[[Venous Thromboembolism]] (VTE):** Used for the treatment and secondary prevention of established **[[deep vein thrombosis]]** (DVT) and **[[Pulmonary Embolism   (Concept chapter Lung)|pulmonary embolism]]** (PE).
* **Post-Operative Prophylaxis:** It has largely surpassed low-dose subcutaneous unfractionated heparin and low-molecular-weight heparins for the prevention of VTE in high-risk patients undergoing major orthopedic surgeries, such as **knee replacement surgery** or **hip replacement surgery**.

#### Adverse Effects
* **Bleeding:** The most common, predictable, and potentially serious adverse effect due to its mechanism of action.
* **[[Definition and Classification of Anemia|Anemia]]:** Can occur, often secondary to occult or prolonged mild bleeding.
* **Nausea:** A commonly reported gastrointestinal side effect.

#### Antidote / Reversal Agent
* **Andexanet alfa:** This is a recombinant, modified human factor Xa decoy protein that acts as a specific antidote. It binds and sequesters the drug, rapidly reversing the anticoagulant effects of direct oral factor Xa inhibitors like apixaban in cases of life-threatening or uncontrolled bleeding.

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
