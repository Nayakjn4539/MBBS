---
status: pending
tags: []
subject: Pharmacology
topic: Cvs-Cardiac Glycosides
up: 583
---

# Sacubitril

> [!warning] Diagram Alert
> mechanism of action of sacubitril and valsartan in heart failure

#### Overview
*   **Sacubitril** is an oral medication utilized in cardiovascular pharmacology that belongs to a relatively new class of drugs known as **[[angiotensin receptor neprilysin inhibitors]]** (**ARNI**).
*   It is co-crystallized and administered in a fixed-dose combination with **valsartan**, which is an **angiotensin receptor blocker** (**ARB**).

#### Mechanism of Action
*   **Sacubitril** is a prodrug that undergoes deesterification in the body to become its active form. 
*   Once active, it works by inhibiting **neprilysin**, a neutral endopeptidase responsible for the enzymatic degradation and inactivation of several important endogenous vasoactive peptides.
*   The key peptides protected from degradation include:
    *   **Natriuretic peptides**: specifically **[[atrial natriuretic peptide]]** (**ANP**), **brain-type natriuretic peptide** (**BNP**), and **C-type natriuretic peptide** (**CNP**).
    *   **[[Bradykinin]]**.
    *   **Substance P**.
*   **Synergistic Effect:** The combination of sacubitril with valsartan provides a dual pharmacological action. It combines the inhibition of the **[[renin-angiotensin-aldosterone system]]** (**RAAS**) via the ARB component with the activation of a beneficial neurohumoral axis through the enhancement of natriuretic peptides.
*   **Physiological Outcomes:** The augmented levels of ANP and BNP lead to:
    *   Promotion of **natriuresis** and **diuresis**.
    *   **Vasodilation** of both arterial and venous blood vessels.
    *   Inhibition of detrimental cardiac remodeling, including **[[thrombosis]]**, **[[fibrosis]]**, and **cardiac myocyte hypertrophy**.
    *   Decreased **renin release** from the kidneys.

#### Clinical Uses
*   **Chronic Heart Failure**: The sacubitril/valsartan combination is indicated for patients with chronic, stable [[heart failure]].
*   Large comparative studies have demonstrated the superiority of sacubitril/valsartan over [[enalapril]] (a standard [[ACE Inhibitors|ACE inhibitor]]) in patients with stable heart failure.
*   **Current Recommendations:** Guidelines currently recommend replacing an ACE inhibitor or an ARB with sacubitril/valsartan in all patients suffering from symptomatic **NYHA class II–III** heart failure.

#### Adverse Effects and Contraindications
*   **[[Angioedema]]**: Because it inhibits the breakdown of bradykinin and substance P, sacubitril carries a risk of inducing angioedema. However, it causes smaller increases in these peptides compared to older experimental drugs like omapatrilat (a dual neprilysin inhibitor and ACE inhibitor), making the rate of angioedema much lower and clinically acceptable.
*   **Major Contraindication**: The sacubitril/valsartan combination is strictly contraindicated for concurrent use with **ACE inhibitors** due to an unacceptably high risk of severe angioedema. 

#### Tabular Summary

| Feature | Description |
| :--- | :--- |
| **Drug Class** | Angiotensin receptor neprilysin inhibitor (ARNI), |
| **Formulation** | Fixed-dose combination with Valsartan, |
| **Enzyme Target** | Inhibits neprilysin |
| **Substrates Preserved** | ANP, BNP, CNP, bradykinin, substance P |
| **Primary Indication** | Chronic heart failure (NYHA class II–III) |
| **Key Adverse Effect** | Angioedema |
| **Absolute Contraindication** | Co-administration with ACE inhibitors |

**Mnemonic**
To remember the action of Sacubitril:
**SAC**ubitril **S**aves **A**NP and **C**NP from cleavage.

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
