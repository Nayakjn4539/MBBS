---
status: pending
tags: []
subject: Pharmacology
topic: Cvs-Antianginal Drugs
up: 614
---

# Phenyl Alkylamine Calcium Channel Blockers

### Phenylalkylamine [[Calcium Channel Blockers]]

**Overview**
The primary representative of the phenylalkylamine class of Calcium Channel Blockers (CCBs) is **verapamil**. Unlike the dihydropyridine class of CCBs (which predominantly act as vasodilators), phenylalkylamines are non-dihydropyridines that exert prominent direct depressant effects on the myocardium in addition to their vascular effects. They are relatively non-selective between the heart and blood vessels.

**Mechanism of Action**
*   **Target Binding:** Binds specifically to the **transmembrane segment 6 of domain IV (IVS6)** on the α1 subunit of the L-type calcium channels.
*   **Ion Blockade:** Inhibits the inward transmembrane movement of calcium ions (Ca2+) into cardiac muscle cells and vascular smooth muscle cells.
*   **State Dependence:** Exhibits **use-dependent (frequency-dependent) blockade**, meaning it binds more effectively to channels in depolarized, rapidly firing cells.
*   **Other Channels:** Also inhibits fast Na+ channels and repolarizing K+ currents (IKr), although it is remarkably not associated with torsades des pointes arrhythmias.

> [!warning] Diagram Alert
> Flowchart showing verapamil blocking L-type calcium channels, leading to decreased intracellular calcium, reduced muscle contractility, and delayed SA/AV nodal conduction

**Pharmacological Effects**
*   **Cardiac Effects (Prominent):**
    *   **Negative Chronotropic Effect:** Depresses the rate of phase 4 depolarization in the sinoatrial (SA) node, leading to a decreased heart rate.
    *   **Negative Dromotropic Effect:** Slows conduction through the atrioventricular (AV) node.
    *   **Negative Inotropic Effect:** Decreases myocardial contractility, thereby reducing cardiac workload and myocardial oxygen consumption.
*   **Vascular Effects:**
    *   Relaxes arterial smooth muscle, causing vasodilation and a decrease in peripheral vascular resistance (afterload).
    *   Dilates coronary arteries, increasing coronary blood flow.
    *   It is a **weak vasodilator** compared to dihydropyridines.
    *   **Does not dilate veins**; hence, it has no effect on venous return or preload.

**Pharmacokinetics**
*   **Absorption & Bioavailability:** Well absorbed orally but undergoes **extensive first-pass metabolism** in the liver, resulting in a low absolute bioavailability (approximately 22%).
*   **Protein Binding:** Highly bound to plasma proteins (approx. 90%).
*   **Metabolism:** Extensively metabolized by [[cytochrome P450]] enzymes, particularly **CYP3A4** and **CYP2C9**.
*   **Active Metabolite:** Its major active metabolite is **norverapamil**, which possesses vasodilator activity but lacks direct effects on heart rate.
*   **Transport Proteins:** It is a substrate and a relatively efficient inhibitor of the efflux transporter **P-glycoprotein (P-gp)**.

**Therapeutic Uses**
| Indication | Rationale / Clinical Note |
| :--- | :--- |
| **[[Angina Pectoris]]** | Effective for **stable angina** (exertional) by reducing myocardial oxygen demand (heart rate × systolic blood pressure). Also a first-line agent for **variant angina** (Prinzmetal/vasospastic) by relieving coronary vasospasm. |
| **[[Cardiac Arrhythmias]]** | Used as a Class IV antiarrhythmic. Effective in slowing ventricular rate in **[[atrial fibrillation]]** and atrial flutter, and for the prevention/termination of **supraventricular tachycardia (SVT)** (due to its AV nodal blocking properties). |
| **[[Cardiovascular Diseases\|Hypertension]]** | Used for lowering blood pressure. Especially useful in elderly patients, or hypertensive patients with co-morbidities like angina, asthma, or diabetes where beta-blockers might be less ideal. |
| **[[Hypertrophic Cardiomyopathy]]** | Improves left ventricular outflow obstruction and symptoms. |
| **Other Uses** | Symptomatic relief in **Raynaud disease** and used as a second-line agent in **migraine prophylaxis**. |

**Adverse Effects**
*   **Gastrointestinal:** **[[Constipation]]** is a very common and hallmark side effect of verapamil, caused by the relaxation of non-vascular smooth muscle in the GI tract.
*   **Cardiovascular:**
    *   **Heart block** (AV block) and severe bradycardia.
    *   Can precipitate or worsen **[[heart failure]]** due to its potent negative inotropic effect.
    *   Hypotension (though reflex tachycardia is minimal or absent due to its direct cardiac depressant effects).
*   **Neurological/Systemic:** Headache, dizziness, and flushing (less common with sustained-release formulations). Ankle edema can occur but is less frequent than with dihydropyridines.

*Mnemonic to remember Verapamil's major features & adverse effects:* **VERAPAMIL**
*   **V** - Vasodilator (coronary and arterial)
*   **E** - Edema (peripheral, less common than amlodipine)
*   **R** - Reduces cardiac contractility (negative inotrope)
*   **A** - AV block / Bradycardia
*   **P** - P-glycoprotein inhibitor
*   **A** - Angina and Arrhythmia treatment
*   **M** - Migraine prophylaxis
*   **I** - Interactions (CYP3A4 inhibitor)
*   **L** - Lacks bowel movements (**Constipation**)

**Contraindications and Drug Interactions**
*   **Beta-blockers:** Concurrent use of verapamil with beta-blockers is **absolutely contraindicated**. Both potently depress SA/AV node conduction and myocardial contractility, leading to a high risk of **total conduction block (asystole)** and severe left ventricular dysfunction.
*   **Heart failure:** Avoid in patients with cardiac dysfunction or heart failure with reduced ejection fraction (HFrEF).
*   **Bradycardia / AV Block:** Contraindicated in patients with pre-existing severe bradycardia, sick sinus syndrome, or higher-degree AV block.
*   **[[Digoxin]]:** Verapamil inhibits P-glycoprotein and decreases the renal/biliary clearance of digoxin, significantly increasing its plasma levels and the risk of digoxin toxicity.
*   **Other P-gp Substrates:** Increases systemic exposure and CNS penetration of drugs like cyclosporine and loperamide.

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
