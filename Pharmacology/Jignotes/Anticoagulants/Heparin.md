---
status: pending
tags: []
subject: Pharmacology
topic: Anticoagulants
up: 680
---

# Heparin

### Heparin and Related Anticoagulants

Heparin is a highly sulfated, acidic glycosaminoglycan that acts as a powerful parenterally administered anticoagulant. It is primarily used for the rapid management and prophylaxis of thromboembolic disorders.

#### Classification of Heparins
*   **Unfractionated Heparin (UFH)**: The standard, naturally occurring high-molecular-weight form of heparin. 
*   **Low Molecular Weight Heparins (LMWH)**: Smaller active fragments obtained by enzymatic or chemical depolymerization of UFH. Examples include Enoxaparin, Dalteparin, Nadroparin, Reviparin, Parnaparin, and Ardeparin.
*   **Fondaparinux**: A synthetic pentasaccharide that mimics the active binding site of heparin.

> [!warning] Diagram Alert
> Flowchart showing Heparin binding to Antithrombin III, leading to the subsequent inactivation of Thrombin (Factor IIa) and Factor Xa in the coagulation cascade

#### Mechanism of Action
*   Heparin exerts its anticoagulant effect indirectly by binding to and activating **Antithrombin III (AT-III)**, a naturally occurring plasma protease inhibitor.
*   **Unfractionated Heparin**: Binding causes a conformational change in AT-III, rapidly accelerating its ability to neutralize activated coagulation factors, primarily **[[Direct Thrombin Inhibitors\|Thrombin]] ([[Coagulation Cascade)|Factor IIa]])** and **Factor Xa**. To inhibit thrombin, the heparin molecule must be long enough to simultaneously bind both AT-III and thrombin.
*   **Low Molecular Weight Heparins**: Because of their shorter chain lengths, LMWHs cannot easily bridge AT-III to thrombin. Therefore, they predominantly inhibit **Factor Xa** with minimal effect on thrombin.
*   **Fondaparinux**: Exclusively and selectively inhibits Factor Xa via AT-III without any effect on thrombin.

#### Clinical Indications
Because of its rapid onset of action, heparin is the preferred anticoagulant for situations requiring immediate anticoagulation:
1.  **[[Deep Vein Thrombosis]] (DVT) and Pulmonary Embolism (PE)**: Used for both the treatment of established VTE and prophylaxis in high-risk immobilized or surgical patients.
2.  **Acute Coronary Syndromes**: Used in the management of Unstable Angina and acute Myocardial Infarction.
3.  **Extracorporeal Circulation**: Maintained patency of cannulae and shunts in patients undergoing Hemodialysis or [[Cardiopulmonary bypass]].
4.  **Cerebral Embolism**: To prevent recurrent showers of emboli.

#### Adverse Effects
*   **Bleeding / Haemorrhage**: The most common and potentially life-threatening complication, occurring in 1% to 5% of patients. Risk is heightened by recent surgery, trauma, or concurrent use of [[antiplatelet drugs]] like [[Aspirin#Aspirin|Aspirin]].
*   **Heparin-Induced Thrombocytopenia (HIT)**: A serious immune-mediated complication occurring in about 0.5% of medical patients 5 to 10 days after therapy initiation. It can lead to paradoxical, life-threatening thrombotic complications (sometimes requiring limb amputation). Women are twice as likely to develop this condition as men.
*   **Other toxicities**: [[Osteoporosis]] (with long-term use), [[Alopecia Areata|Alopecia]], [[Hyperkalemia]], and Skin necrosis.

> **Mnemonic for Heparin Side Effects: HOT** 
> *   **H**yperkalemia / **H**air loss (Alopecia)
> *   **O**steoporosis
> *   **T**hrombocytopenia (HIT)

#### Reversal of Heparin Toxicity (Antidote)
If life-threatening bleeding occurs, the anticoagulant effect of heparin can be neutralized using **Protamine sulfate**, a highly basic peptide isolated from salmon sperm.
*   **Dose**: 1 mg of Protamine sulfate neutralizes approximately 100 units of circulating heparin.
*   **Administration**: Must be infused slowly via IV (maximum 50 mg over 10 minutes). Rapid infusion can trigger severe [[Postural Hypotension|hypotension]], noncardiogenic pulmonary edema, and pulmonary vasoconstriction.
*   **Efficacy differences**: Protamine fully reverses UFH, only *partially* reverses LMWH, and has *no effect* on Fondaparinux.

#### Comparison of UFH and LMWH

| Feature | Unfractionated Heparin (UFH) | Low Molecular Weight Heparins (LMWH) |
| :--- | :--- | :--- |
| **Primary Target** | Factor Xa and Factor IIa | Preferentially Factor Xa |
| **Bioavailability (SC route)** | Variable and lower | High and predictable |
| **Half-life** | Short (dose-dependent) | Longer (allows once or twice daily dosing) |
| **Clearance** | Reticuloendothelial system / Macrophages | Primarily renal (Requires dosage adjustment in [[Acute renal failure\|renal failure]]) |
| **Routine Laboratory Monitoring**| Requires frequent monitoring of **[[Activated Partial Thromboplastin Time\|Activated Partial Thromboplastin Time]] (aPTT)** | Not routinely required (Anti-Factor Xa assay only in specific cases like obesity or pregnancy) |
| **Risk of HIT** | Higher | Much lower |
| **Reversibility with Protamine** | Complete reversal | Partial reversal |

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
