---
status: pending
tags: []
subject: Pharmacology
topic: Cvs-Antianginal Drugs
up: 612
---

# Ivabradine

**Ivabradine** is a novel, specific heart rate-lowering medication utilized in the management of cardiovascular conditions like stable angina and [[Heart failure|congestive heart failure]]. It belongs to the pharmacological class of **hyperpolarization-activated cyclic nucleotide-gated channel blockers** (HCN channel blockers).

#### **Mechanism of Action**
*   **Target**: It selectively blocks the **funny current ($I_f$)** (a mixed Na⁺/K⁺ inward current) mediated by the hyperpolarization-activated cyclic nucleotide-gated channels located within the **sinoatrial node**.
*   **Effect**: By inhibiting this ionic current, it slows the spontaneous diastolic depolarization phase of the pacemaker action potential.
*   **Result**: This leads to a dose-dependent reduction in the **heart rate**.
*   **Key Advantage**: Unlike beta blockers or non-dihydropyridine [[calcium channel blockers]], ivabradine lowers the heart rate *without* exerting any negative inotropic effect. This means it does not impair **myocardial contractility** or alter intracardiac conduction outside the sinoatrial node.
*   **Antianginal Benefit**: A slower heart rate prolongs diastolic filling time (increasing coronary blood flow) and decreases overall **myocardial oxygen demand**, thereby alleviating myocardial ischemia.

> [!warning] Diagram Alert
> flowchart depicting the mechanism of action of ivabradine on the sinoatrial node action potential specifically showing the inhibition of the funny current and the resultant prolongation of diastolic depolarization

#### **Clinical Indications (Uses)**
*   **FDA-Approved Uses**:
    *   **Chronic congestive heart failure**: It is used for symptomatic relief to reduce hospitalizations and mortality in patients with heart failure with reduced ejection fraction (HFrEF) who are on maximum tolerated beta blockers or possess contraindications to them.
*   **Off-Label Uses**:
    *   **Stable angina**: Used as a second-line antianginal therapy when beta blockers are poorly tolerated or inadequately control the heart rate.
    *   **Inappropriate sinus tachycardia**.
    *   **Postural tachycardia syndrome (POTS)**.

#### **Adverse Effects**
*   **Visual Disturbances**: A hallmark side effect is **luminous phenomena** (also known as phosphenes or colored halos). This happens because the drug can inadvertently interact with and block similar HCN channels present in the **[[retina]]**. These visual symptoms are usually transient, dose-dependent, and can be minimized through dose reduction or complete discontinuation.
*   **Cardiovascular**: **[[Bradycardia]]** (excessive slowing of the heart rate) secondary to its direct inhibitory action on the sinoatrial node.

#### **Dosage**
*   The typical oral dosage usually ranges from **5 to 15 mg/day**.

#### **Mnemonic to Remember Ivabradine**
* **"Funny IVA has Bright Visions"**
    *   **Funny**: Blocks the **funny current**
    *   **IVA**: **Ivabradine**
    *   **Bright Visions**: Causes **luminous phenomena** (visual halos/phosphenes)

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
