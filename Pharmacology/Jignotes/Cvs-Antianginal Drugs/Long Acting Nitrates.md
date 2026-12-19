---
status: pending
tags: []
subject: Pharmacology
topic: Cvs-Antianginal Drugs
up: 607
---
# Long Acting Nitrates

## Overview
Long-acting nitrates are a class of antianginal drugs primarily used for the long-term prophylaxis and management of [[angina pectoris]] and chronic heart failure. Unlike short-acting formulations (like sublingual nitroglycerin) which are used to acutely abort anginal attacks, long-acting nitrates are formulated to provide sustained vasodilation over hours.

**Key Drugs in this Class:**
*   **Isosorbide dinitrate (ISDN)** (Oral, sustained release)
*   **Isosorbide mononitrate (ISMN)** (Oral, sustained release)
*   **Nitroglycerin (Glyceryl trinitrate)** (Transdermal patch, sustained-release oral capsules, ointment)
*   **Erythrityl tetranitrate**
*   **Pentaerythritol tetranitrate**

---

## Mechanism of Action
The mechanism of action for long-acting nitrates is identical to that of short-acting nitrates; the difference lies in their pharmacokinetics and delivery methods. 

1.  **Denitration:** Organic nitrates undergo enzymatic denitration within smooth muscle cells to release **[[nitric oxide]] (NO)**.
2.  **Enzyme Activation:** NO stimulates the cytosolic enzyme **guanylate cyclase**.
3.  **Intracellular Messenger:** This leads to an increase in intracellular levels of **cyclic guanosine monophosphate (cGMP)**.
4.  **Muscle Relaxation:** Elevated cGMP activates protein kinase G (PKG), which leads to the dephosphorylation of **[[myosin light chain kinase]] (MLCK)** and reduced intracellular calcium.
5.  **Vasodilation:** This cascade results in the relaxation of vascular smooth muscle.

> [!warning] Diagram Alert
> Flowchart showing the conversion of nitrates to NO, activation of guanylate cyclase, increase in cGMP, and resulting vascular smooth muscle relaxation

### Hemodynamic Effects
*   **Venodilation (Primary effect):** Dilation of capacitance veins leads to pooling of blood in the venous system $\rightarrow$ **Decreased preload** (reduced ventricular end-diastolic volume and pressure) $\rightarrow$ Decreased myocardial wall tension $\rightarrow$ **Decreased myocardial oxygen demand**.
*   **Arteriodilation (Secondary effect at higher doses):** Dilation of large epicardial coronary arteries and collateral vessels improves blood supply to ischemic areas. Decreased peripheral vascular resistance leads to a slight decrease in **afterload**.

---

## Pharmacokinetics

| Drug | Bioavailability | Route/Formulation | Duration of Action | Important Notes |
| :--- | :--- | :--- | :--- | :--- |
| **Isosorbide dinitrate** | Low (~20%) due to extensive first-pass metabolism | Oral (Sustained release) | 4–8 hours (up to 12-24h for extended release) | Metabolized in the liver to active metabolites, including isosorbide mononitrate. |
| **Isosorbide mononitrate** | High (~100%) as it bypasses first-pass metabolism | Oral (Extended release) | $\ge$ 12–24 hours | Active metabolite of ISDN. Does not undergo presystemic hepatic metabolism, providing highly predictable and consistent blood levels. |
| **Nitroglycerin** | Poor orally | Transdermal patch, Ointment | 10–12 hours (Patch) | Patch is applied for 12 hours and removed for 12 hours to prevent tolerance. |

---

## Clinical Uses
1.  **Prophylaxis of Stable Angina Pectoris:** Used on a regular schedule to prevent anginal attacks and improve exercise tolerance. Often combined with beta-blockers or [[calcium channel blockers]].
2.  **Prophylaxis of Variant Angina (Prinzmetal's Angina):** Highly effective in relieving and preventing coronary artery vasospasm.
3.  **Management of Congestive Heart Failure:** Used for preload reduction. The combination of isosorbide dinitrate and hydralazine (an arterial vasodilator) is particularly beneficial in treating chronic heart failure, especially in African American patients or those who cannot tolerate ACE inhibitors or [[Angiotensin Receptor Blockers|ARBs]].

---

## Adverse Effects
The adverse effects are largely extensions of their potent vasodilatory properties:
*   **Headache:** The most common side effect (throbbing in nature, due to meningeal vasodilation).
*   **[[Postural Hypotension]]:** Can lead to dizziness, weakness, and fainting, especially when standing suddenly.
*   **Reflex Tachycardia:** A compensatory response to the drop in blood pressure. Co-administration with a beta-blocker can mitigate this.
*   **Facial Flushing:** Due to dilation of cutaneous blood vessels.

---

## Nitrate Tolerance (Tachyphylaxis)
Continuous, uninterrupted exposure to long-acting nitrates or transdermal patches rapidly leads to **nitrate tolerance**, where the blood vessels become desensitized to the vasodilatory effects. 
*   **Mechanism:** Believed to be multifactorial, involving the depletion of tissue sulfhydryl (-SH) groups, generation of free radicals (oxidative stress), and compensatory neurohormonal activation.
*   **Prevention:** Tolerance can be reliably prevented by instituting a daily **nitrate-free interval** of 10 to 12 hours. 
    *   *For exertional angina:* The interval is usually scheduled at night when myocardial oxygen demand is lowest (e.g., removing the transdermal patch at bedtime).
    *   *For variant angina:* Because coronary spasms often peak early in the morning, the nitrate-free interval is typically scheduled in the late afternoon.

---

## Contraindications and Drug Interactions

### Absolute Contraindications
*   **Co-administration with Phosphodiesterase-5 inhibitors (PDE-5 inhibitors):** Drugs like sildenafil, tadalafil, and vardenafil inhibit the breakdown of cGMP. Combining them with nitrates (which increase cGMP production) leads to massive, potentially fatal **profound hypotension**. A gap of at least 24 hours (or 48 hours for longer-acting tadalafil) is required between the use of these agents.
*   **Hypertrophic Obstructive Cardiomyopathy (HOCM):** Vasodilation can worsen the left ventricular outflow tract obstruction.
*   **Right Ventricular Infarction:** These patients are highly dependent on adequate preload to maintain cardiac output; nitrates can cause severe cardiovascular collapse.
*   **Severe Hypotension or Hypovolemia.**
*   **Raised Intracranial Pressure:** Nitrates can further elevate intracranial pressure due to cerebral vasodilation.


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
