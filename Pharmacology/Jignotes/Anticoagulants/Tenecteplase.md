---
status: pending
tags: []
subject: Pharmacology
topic: Anticoagulants
up: 701
---

# Tenecteplase

#### Overview
Tenecteplase is an advanced, genetically engineered variant of recombinant tissue plasminogen activator (rt-PA). It falls under the category of fibrinolytic agents (also known as thrombolytic drugs), which are primarily used to dissolve pathological clots in the bloodstream. 

*Disclaimer: While the core therapeutic indications and classification of Tenecteplase are derived from the provided sources, some specific pharmacokinetic details, molecular differences, and expanded contraindications included below to provide a comprehensive exam-ready response are from outside of the given sources. You may want to independently verify that information.*

#### Mechanism of Action
*   **Clot Dissolution:** As a plasminogen activator, Tenecteplase binds to the [[Coagulation Cascade)|fibrin]] component of a thrombus and selectively converts trapped plasminogen into [[Fibrinolytics\|plasmin]].
*   **Fibrin Degradation:** Plasmin is an active enzyme that breaks down the fibrin meshwork of the blood clot, leading to clot dissolution and restoration of blood flow to the ischemic tissue.
*   **Fibrin Specificity:** It exhibits high fibrin specificity, meaning it preferentially activates plasminogen that is already bound to a thrombus, minimizing systemic [[fibrinogen]] depletion.

> [!warning] Diagram Alert
> Flowchart demonstrating the mechanism of action of plasminogen activators binding to a fibrin clot and converting plasminogen to plasmin to induce fibrinolysis

#### Clinical Indications
The primary use of Tenecteplase is directed toward acute, life-threatening thromboembolic events:
*   **Acute Myocardial Infarction (MI):** Indicated specifically for ST segment elevation myocardial infarction (STEMI) and high-risk non-ST segment elevation myocardial infarction (NSTEMI) to achieve rapid reperfusion of the infarcted area of the myocardium.
*   **Timing is Critical:** Thrombolysis with agents like Tenecteplase should ideally be initiated within 1–2 hours of the onset of [[Myocardial Infarction)|myocardial infarction]] symptoms.
*   **Alternative to PCI:** If primary percutaneous coronary intervention (PCI) with stenting cannot be performed promptly, fibrinolytic agents become the preferred reperfusion strategy.

#### Pharmacokinetics and Advantages
*   **Prolonged Half-Life:** Due to structural modifications from native [[alteplase]], Tenecteplase has a longer biological half-life.
*   **Bolus Administration:** Its extended half-life allows it to be administered as a single intravenous (IV) bolus rather than a continuous infusion, allowing for much faster and easier administration in emergency settings.
*   **Resistance:** It is more resistant to inactivation by plasminogen activator inhibitor-1 (PAI-1).

#### Comparison with Selected Fibrinolytics

| Feature | Alteplase (t-PA) | [[Reteplase]] | Tenecteplase |
| :--- | :--- | :--- | :--- |
| **Structure** | Native human rt-PA | Deletion mutant of t-PA | Mutated rt-PA |
| **Fibrin Specificity**| Moderate | Lower selectivity for fibrin bound plasminogen | High |
| **Administration** | Bolus followed by IV infusion | Double IV bolus | Single IV bolus |
| **Half-life** | Short (~5 min) | Intermediate (13–16 min) | Long (~20-24 min) |

#### Adverse Effects
*   **Hemorrhage:** The most significant and dangerous adverse effect is bleeding, particularly intracranial hemorrhage or major gastrointestinal bleeding.
*   **Hypotension:** Mild reduction in [[blood pressure]].
*   **Reperfusion Arrhythmias:** Restoration of blood flow to the myocardium can trigger transient [[Common pre-operarive problems and management#Arrhythmias|arrhythmias]].

#### Contraindications
Since it is a potent clot-buster, it is absolutely contraindicated in situations with a high risk of catastrophic bleeding:
*   Active internal bleeding
*   History of hemorrhagic stroke
*   Recent intracranial or intraspinal surgery
*   Severe uncontrolled [[Systemic hypertension|hypertension]]
*   Suspected [[aortic dissection]]

#### Mnemonic for Fibrinolytic Contraindications
**BLEEDING**
**B** - Bleeding internally (active)
**L** - Lesion (intracranial neoplasm)
**E** - Elevated blood pressure (severe, uncontrolled)
**E** - Extensive surgery or trauma recently
**D** - Dissection of aorta
**I** - [[Seizures|Ischemic stroke]] within the past 3 months
**N** - Neuroaxial surgery recently
**G** - [[Upper GI bleeding|Gastrointestinal bleeding]] history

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
