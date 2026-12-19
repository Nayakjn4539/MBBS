---
status: pending
tags: []
subject: Pharmacology
topic: Cvs-Antianginal Drugs
up: 613
---

# Calcium Channel Blockers as Antianginal

### Classification of Calcium Channel Blockers (CCBs)

[[Calcium Channel Blockers]] (CCBs) are a primary class of antianginal drugs that treat [[ischemic heart disease]] by altering the balance of myocardial oxygen demand and myocardial oxygen supply. They are structurally and functionally divided into three main chemical classes:

*   **Phenylalkylamines (Non-Dihydropyridines):** Prototype is Verapamil. It is highly cardioselective, predominantly affecting the myocardium to reduce heart rate and myocardial contractility.
*   **Benzothiazepines (Non-Dihydropyridines):** Prototype is Diltiazem. It exerts intermediate effects, acting on both [[cardiac muscle]] and vascular smooth muscle.
*   **Dihydropyridines (DHPs):** Includes Amlodipine, Nifedipine, Felodipine, Isradipine, and Nicardipine. They have a much greater affinity for vascular calcium channels than cardiac ones, making them potent peripheral vasodilators. 

| Class | Prototype Drug | Primary Site of Action | Main Clinical Effect |
| :--- | :--- | :--- | :--- |
| **Phenylalkylamines** | Verapamil | [[Heart]] | Negative inotropic effect & chronotropic effect |
| **Benzothiazepines** | Diltiazem | Heart & [[Blood vessels]] | Moderate vasodilation & cardiac depression |
| **Dihydropyridines** | Amlodipine, Nifedipine | Peripheral vasculature | Strong vasodilation, decreased afterload |

---

### Mechanism of Action in Angina

Calcium Channel Blockers reduce the frequency and severity of angina attacks through multiple physiological mechanisms. 

> [!warning] Diagram Alert
> Flowchart demonstrating the mechanism of action of CCBs on L-type calcium channels leading to peripheral vasodilation, decreased afterload, and reduced myocardial oxygen demand

1. **Ion Channel Blockade:** All approved CCBs bind to the alpha-1 subunit of L-type calcium channels in the heart and smooth muscle of the coronary vasculature and peripheral vasculature. They block the inward movement of extracellular calcium ions.
2. **Reduction of Myocardial Oxygen Demand:**
    *   **Vascular Effects:** By blocking calcium entry in vascular smooth muscle, they cause relaxation and vasodilation mainly in the arterioles (veins are generally unaffected). This decreases peripheral vascular resistance (afterload), thereby decreasing the workload of the heart.
    *   **Cardiac Effects:** Verapamil and Diltiazem directly depress myocardial contractility (negative inotropy) and slow the sinoatrial node and atrioventricular node conduction (negative chronotropy). This directly lowers myocardial oxygen consumption.
3. **Increase in Myocardial Oxygen Supply:** CCBs dilate the coronary arteries, increasing coronary blood flow and relieving coronary vasospasm.

---

### Therapeutic Uses in Angina

*   **Variant Angina (Prinzmetal Angina):** CCBs are highly effective and are considered drugs of choice. They directly prevent and reverse the coronary artery spasm that provokes this specific type of angina.
*   **Stable Angina (Exertional Angina):** CCBs are first-line treatments alongside or as alternatives to Beta-blockers. They improve exercise tolerance and decrease ST-segment depression by lowering overall myocardial oxygen demand.
*   **Unstable Angina:** Short-acting DHPs (like immediate-release Nifedipine) should *not* be used alone, as they can cause reflex tachycardia and worsen myocardial ischemia. If used, DHPs must be combined with Beta-blockers.

### Drug Combinations 

*   **CCBs + Beta-blockers:** Dihydropyridines are frequently combined with Beta-blockers. The Beta-blocker suppresses the reflex tachycardia induced by the DHP's potent vasodilation.
*   **Dangerous Combinations:** **DO NOT** combine Verapamil or Diltiazem with Beta-blockers. Because both independently suppress the sinoatrial node and atrioventricular node, concurrent use can lead to severe [[bradycardia]], [[atrioventricular block]], and depressed left ventricular function.

---

### Adverse Effects & Contraindications

Different classes of CCBs present distinct side effect profiles based on their tissue selectivity:

*   **Dihydropyridines (Amlodipine, Nifedipine):**
    *   **Peripheral edema:** Especially ankle edema, resulting from increased hydrostatic pressure due to precapillary dilation. 
    *   **Reflex tachycardia:** Fast-acting DHPs can trigger sympathetic discharge.
    *   **Vasodilatory effects:** Headache, facial flushing, and dizziness.
*   **Non-Dihydropyridines (Verapamil, Diltiazem):**
    *   **[[Constipation]]:** Very common with Verapamil due to effects on gastrointestinal smooth muscle.
    *   **Cardiac depression:** Bradycardia and atrioventricular block.
    *   **Contraindications:** Must be avoided in patients with severe bradycardia, high-degree atrioventricular block, and [[heart failure]] with reduced ejection fraction.

*Mnemonic for CCB side effects:*
**"Very Constipated, Always Edematous"** 
**V**erapamil = **C**onstipation 
**A**mlodipine = **E**dema (peripheral)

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
