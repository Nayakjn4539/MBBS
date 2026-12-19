---
status: pending
tags: []
subject: Biochemistry
topic: Biomarkers Of Cvd
up: 417
---
# C-reactive protein in Cardiovascular disease

### [[C-Reactive Protein]] (CRP) Overview

C-reactive protein (CRP) is an important acute phase protein and a beta-globulin with a molecular weight of 115–140 kD. It was originally named for its ability to react with the C-polysaccharide of the capsule of [[Streptococcus Pneumoniae\|pneumococci]]. It is primarily synthesized by [[Bilirubin Metabolism\|hepatocytes]] in the liver and by adipocytes in response to [[Cytokines|cytokines]], predominantly Interleukin-6 (IL-6) and Interleukin-1 (IL-1), during tissue injury or inflammation. 

In the context of [[Cardiovascular Diseases|cardiovascular disease]] (CVD), CRP is not merely a bystander or a marker of inflammation; it actively participates in the atherothrombotic process. 

---

### Pathogenesis of CRP in [[Atherosclerosis]]

Atherosclerosis has a strong inflammatory component, and CRP contributes to this via multiple mechanisms:

*   **Complement Activation:** CRP selectively binds to modified [[Low Density Lipoprotein|Low-density lipoprotein]] (LDL) and activates the [[complement system]], promoting plaque formation.
*   **Endothelial Dysfunction:** CRP directly inhibits endothelial nitric oxide synthase (eNOS), reducing [[nitric oxide]] (NO) production and impairing vascular relaxation.
*   **Adhesion Molecule Expression:** CRP induces the expression of various cell adhesion molecules on the endothelium, such as [[C-reactive protein in Cardiovascular disease|ICAM]], VCAM, and selectins, facilitating leukocyte recruitment into the arterial wall.
*   **Pro-thrombotic Effect:** CRP induces the expression of plasminogen activator inhibitor-1 (PAI-1), thereby inhibiting [[fibrinolysis]] and promoting arterial thrombosis.
*   **Macrophage Activation:** It enhances [[Phagocytosis|phagocytosis]] by [[macrophages]], leading to the formation of lipid-laden foam cells.

> [!warning] Diagram Alert
> Flowchart demonstrating the role of CRP in atherosclerosis, showing the sequence from IL-6 stimulation -> Liver CRP production -> eNOS inhibition, Complement activation, and Adhesion molecule expression -> Plaque formation and thrombosis.

---

### High-Sensitivity CRP (hs-CRP)

Standard CRP tests are used to detect gross inflammation or infection (levels often reaching 50 mg/L or up to 1000 times normal). However, for cardiovascular risk prediction, baseline micro-inflammation must be measured using a high-sensitivity CRP assay (ultra-sensitive CRP). 

*   **Technique:** Uses nephelometry or immunoturbidimetry to detect extremely low levels of CRP (1–10 mg/L).
*   **Clinical Significance:** It serves as a powerful, independent predictor for future [[Myocardial Infarction)|myocardial infarction]] (MI) and [[Stroke and Rheumatic Heart Disease|stroke]] within the next 12 months. 
*   **Diagnostic Value:** Nearly 50% of heart attacks and strokes occur in patients who do not have hypercholesterolemia. hs-CRP testing helps identify these hidden at-risk patients who require medical intervention despite "normal" [[cholesterol]] levels.

---

### Cardiovascular Risk Stratification using hs-CRP

The American Heart Association/Centers for Disease Control established specific cutoff values for hs-CRP to predict cardiovascular risk:

| **hs-CRP Level (mg/L)** | **Cardiovascular Risk Level** | **Clinical Recommendation/Interpretation** |
| :--- | :--- | :--- |
| **< 1.0 mg/L** | Low Risk | Single measurement is typically sufficient. |
| **1.0 – 3.0 mg/L** | Average / Borderline Risk | Indicates moderate risk; serial samples at 1-week intervals may be needed. |
| **> 3.0 mg/L** | High Risk | High risk for future myocardial infarction; warrants active medical intervention. |
| **> 10.0 mg/L** | Non-cardiac Inflammation | Indicates a significant acute phase reaction (e.g., active infection, trauma, collagen disorders); should not be used to assess cardiovascular risk at this time. |

*Note: If the value is >10 mg/L, the test should be repeated after the acute inflammatory condition has resolved to accurately assess CVD risk.*

---

### Therapeutic Implications

*   **[[HMG-CoA Reductase Inhibitors|Statins]]:** HMG-CoA reductase inhibitors (statins) not only lower [[Lipid Metabolism And Transport/Cholesterol\|LDL cholesterol]] but have pleiotropic anti-inflammatory effects. Statin therapy has been proven to significantly reduce both hs-CRP levels and the overall incidence of myocardial infarction.
*   **Lifestyle Modifications:** Regular exercise, weight loss, and smoking cessation also help lower baseline CRP levels.

---

### Mnemonic for CRP Pathogenesis in CVD

To easily remember how CRP damages the vascular system, use the mnemonic **"CRP BAD"**:
*   **C** = **C**omplement activation (binds to LDL)
*   **R** = **R**educes nitric oxide (inhibits eNOS)
*   **P** = **P**laque formation & **P**ro-thrombotic (PAI-1 induction)
*   **B** = **B**inds adipocytes and hepatocytes (sites of origin)
*   **A** = **A**dhesion molecules increased (ICAM, VCAM)
*   **D** = **D**ecreases fibrinolysis 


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
