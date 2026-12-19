---
status: pending
tags: []
subject: Pharmacology
topic: Anti-Adrenergic Drugs
up: 103
---

# Prazosin

### **Drug Classification & Overview**
Prazosin is the prototype selective $\alpha_1$-adrenergic receptor antagonist. Chemically, it is a quinazoline derivative. It is primarily utilized in cardiovascular and urological pharmacotherapy to lower [[blood pressure]] and relieve urinary obstruction symptoms.

---

### **Mechanism of Action**
*   **Vascular Effects:** Prazosin competitively antagonizes $\alpha_1$-adrenergic receptors (with similar affinity for the $\alpha_{1A}$, $\alpha_{1B}$, and $\alpha_{1D}$ subtypes) located on vascular smooth muscle. This blockade dilates both arterioles (resistance vessels) and veins (capacitance vessels). By reducing peripheral vascular resistance and [[venous return]], it decreases cardiac preload without significantly impacting [[cardiac output]] or heart rate.
*   **Lack of Reflex Tachycardia:** Because prazosin is highly selective for $\alpha_1$ receptors over $\alpha_2$-adrenergic receptors (1000-fold greater affinity), it leaves presynaptic $\alpha_2$ receptors unblocked. This allows the autoregulation of [[norepinephrine]] release to remain fully intact, preventing the marked reflex tachycardia typically seen with nonselective alpha-blockers. It also suppresses sympathetic outflow from the [[central nervous system]] and depresses baroreflex function.
*   **Prostatic Effects:** It antagonizes $\alpha_1$ receptors in the bladder neck, prostate capsule, and prostatic urethra, leading to smooth muscle relaxation and decreased resistance to urine outflow.

> [!warning] Diagram Alert
> Flowchart demonstrating the mechanism of alpha-1 blockade on vascular smooth muscle leading to decreased peripheral resistance and reduced preload, contrasting it with the mechanism on prostatic smooth muscle leading to enhanced urine outflow

---

### **Pharmacokinetics (ADME)**
| Parameter | Description |
| :--- | :--- |
| **Absorption** | Well absorbed after oral administration; bioavailability ranges from 50% to 70%. Peak plasma concentrations are achieved within 1 to 3 hours. |
| **Distribution** | Highly bound (~95%) to [[plasma proteins]], primarily to $\alpha_1$-acid glycoprotein. Inflammatory conditions can alter the level of this protein and thereby change the free fraction of the drug. |
| **Metabolism** | Extensively metabolized in the liver. |
| **Excretion** | Very little unchanged drug is excreted by the kidneys. |
| **Half-Life** | The elimination half-life ($t_{1/2}$) is approximately 3 hours, but this can be prolonged to 6-8 hours in patients with [[Heart failure\|congestive heart failure]]. Its duration of action in treating hypertension extends to 7-10 hours. |

---

### **Therapeutic Uses**
*   **[[Cardiovascular Diseases|Hypertension]]:** Used for mild-to-moderate hypertension, although it is generally not recommended as a first-line monotherapy.
*   **[[Benign Prostatic Hyperplasia]] ([[Geriatric Health Problems|BPH]]):** Highly effective in providing symptomatic relief by improving urinary flow, though its use for BPH is technically off-label according to some regulatory guidelines.
*   **[[Scorpion Sting]]:** Considered the drug of choice to manage hypertension and [[Hemodynamic Pulmonary Edema|pulmonary edema]] precipitated by scorpion envenomation (which causes massive sympathetic overactivity).
*   **Raynaud Syndrome:** Decreases the frequency of digital vasospasm in affected patients.
*   *[[General Medicine/Jignotes/Endocrine/Pheochromocytoma]]]:** Can be utilized as an alternative preoperative agent to manage episodic severe hypertension.
*   **[[Heart Failure]]:** Occasionally beneficial for patients with mitral valvular insufficiency or aortic valvular insufficiency by reducing cardiac afterload.

---

### **Adverse Effects & Precautions**
*   **First-Dose Effect / Orthostatic Hypotension:** The most prominent adverse event is severe [[postural hypotension]] (a sudden drop in blood pressure upon standing) that can result in [[syncope]] (fainting). This primarily happens after the very first dose, requiring patients to remain recumbent. Tolerance to this effect typically develops after a few days of continuous use.
*   **CNS & General Effects:** Fatigue, drowsiness, headache, and dizziness are relatively common.
*   **Favorable Metabolic Profile:** Unlike beta blockers and [[thiazide diuretics]], prazosin favorably impacts the [[Lipid Metabolism And Transport|lipid profile]]. It decreases [[low-density lipoproteins]] ([[Low Density Lipoprotein|LDL]]) and [[triglycerides]], while increasing [[high-density lipoproteins]] ([[High Density Lipoprotein|HDL]]). 

---

### **Dosage and Administration**
*   **Initial Dose:** 1 mg, administered orally at bedtime. The bedtime administration ensures the patient remains recumbent, drastically lowering the risk of syncope from the first-dose effect.
*   **Titration:** The dose is titrated gradually depending on the blood pressure response. The usual oral dose is 0.5-4 mg administered twice or thrice a day. 
*   **Maximal Dose:** Up to 20 mg per day for hypertension. For BPH, therapeutic benefits are generally seen at 1 to 5 mg twice daily.

---

### **Mnemonic for Prazosin**
Remember the key features of Prazosin with the acronym **PRAZOSIN**:
*   **P** - **P**ostural hypotension / **P**rostate relief (BPH)
*   **R** - **R**aynaud's syndrome (decreases vasospasm)
*   **A** - **A**lpha-1 antagonist (selective)
*   **Z** - **Z**zz (Take the first dose at bedtime to avoid fainting)
*   **O** - **O**rthostatic syncope (First-dose effect)
*   **S** - **S**corpion sting (Drug of Choice)
*   **I** - **I**mproves lipid profile (Raises HDL, lowers LDL)
*   **N** - **N**o reflex tachycardia (because $\alpha_2$ receptors are spared)

---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
