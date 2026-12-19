---
status: pending
tags: []
subject: Pharmacology
topic: Cvs-Antianginal Drugs
up: 615
---

# Benzothiazepine Calcium Channel Blockers

Diltiazem is the prototype and exclusively utilized member of the benzothiazepine class of [[calcium channel blockers]] (CCBs). It belongs to the broader category of non-dihydropyridine CCBs. Its pharmacological profile places its cardiac and vascular effects squarely between the highly vasoselective dihydropyridines (e.g., nifedipine, amlodipine) and the highly cardioselective phenylalkylamines (e.g., verapamil). 

> [!warning] Diagram Alert
> mechanism of action of diltiazem on l type calcium channels in cardiac and vascular smooth muscle cells

#### Mechanism of Action
*   **Target Binding:** Diltiazem binds specifically to the cytoplasmic bridge between domain III and domain IV of the alpha1 subunit of the L-type calcium channels.
*   **Ion Blockade:** It blocks the inward movement of calcium ions into the intracellular space during membrane depolarization.
*   **Tissue Specificity:** It exhibits a balanced affinity for both cardiac myocytes (including nodal tissue) and vascular smooth muscle cells.

#### Pharmacological and Hemodynamic Effects
The antianginal efficacy of diltiazem is achieved through a combination of vascular and cardiac mechanisms that ultimately restore the balance between myocardial oxygen demand and myocardial oxygen supply.

1.  **Vascular Effects:**
    *   **Arteriolar Vasodilation:** Relaxes peripheral arteriolar vasculature, leading to a decrease in systemic vascular resistance and afterload. *Note: It does not significantly dilate veins, so preload is unaffected.*
    *   **Coronary Vasodilation:** Dilates coronary arteries and relieves coronary artery vasospasm, directly increasing coronary blood flow.
2.  **Cardiac Effects:**
    *   **Negative Chronotropy:** Depresses the rate of the sinoatrial node pacemaker, resulting in a decreased heart rate.
    *   **Negative Dromotropy:** Slows electrical conduction through the atrioventricular node. This is a use-dependent blockade (enhanced at higher stimulation frequencies).
    *   **Negative Inotropy:** Mildly decreases the force of myocardial contraction, though this effect is less pronounced than that of verapamil.

#### Therapeutic Uses in Ischemic Heart Disease
Diltiazem is highly versatile in managing various forms of [[ischemic heart disease]] due to its dual action on the heart and blood vessels.

| Type of Angina | Mechanism of Benefit |
| :--- | :--- |
| **Stable angina (Exertional)** | Decreases myocardial oxygen demand by lowering heart rate, [[blood pressure]], and myocardial contractility. |
| **Variant angina (Prinzmetal)** | Relaxes coronary smooth muscle, preventing and reversing coronary artery vasospasm to increase myocardial oxygen supply. |
| **Unstable angina** | Used when symptoms persist despite beta-blocker therapy or when beta-blockers are contraindicated (provided there is no severe left ventricular dysfunction). |

*Non-Anginal Uses:* Management of [[Systemic hypertension|hypertension]] and rate control in supraventricular tachyarrhythmias (like [[atrial fibrillation]]).

#### Pharmacokinetics
*   **Absorption:** Well absorbed after oral administration.
*   **Metabolism:** Undergoes extensive first-pass metabolism in the liver primarily via cytochrome P450 3A4 (CYP3A4). 
*   **Active Metabolites:** Yields an active metabolite called desacetyldiltiazem which retains partial vasodilatory properties.
*   **Half-Life:** Approximately 3 to 7 hours. It is frequently formulated as sustained-release or extended-release capsules to allow once-daily or twice-daily dosing, ensuring constant plasma drug concentrations and preventing reflex sympathetic spikes.

#### Adverse Effects and Toxicity
Diltiazem generally has a highly favorable side effect profile compared to other classes of CCBs. 

*   **Vasodilatory Effects:** Headache, flushing, dizziness, and [[Postural Hypotension|hypotension]] (less frequent than with dihydropyridines).
*   **Cardiac Effects:** [[Bradycardia]], [[atrioventricular block]], and precipitation or worsening of [[heart failure]] due to its negative inotropic and chronotropic effects.
*   **Other Effects:** Mild gastrointestinal upset and rash. It causes significantly less [[constipation]] compared to verapamil and less peripheral edema compared to dihydropyridines.

#### Contraindications and Drug Interactions

**1. Beta-Adrenergic Blockers:**
*   **Interaction:** Both drug classes depress sinoatrial node automaticity, slow atrioventricular conduction, and decrease myocardial contractility.
*   **Result:** Concurrent use is generally contraindicated as it can precipitate heart block, severe bradycardia, and acute heart failure.

**2. Underlying Cardiac Pathology:**
*   Avoid in patients with pre-existing second- or third-degree atrioventricular block, [[sick sinus syndrome]], or severe left ventricular dysfunction (heart failure with reduced ejection fraction).

**3. Pharmacokinetic Interactions:**
*   Diltiazem is an inhibitor of CYP3A4 and P-glycoprotein. It can significantly increase the plasma concentrations and toxicity risk of other drugs metabolized by these pathways, such as statins (e.g., [[simvastatin]]), [[cyclosporine]], and [[digoxin]].

> **Mnemonic for Diltiazem Effects:** **DILT**
> **D**ilates coronary and peripheral arteries
> **I**notropic effect is mildly negative
> **L**owers heart rate and AV conduction
> **T**reats Angina, Arrhythmias, and Hypertension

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
