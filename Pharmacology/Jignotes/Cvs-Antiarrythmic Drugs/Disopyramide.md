---
status: pending
tags: []
subject: Pharmacology
topic: Cvs-Antiarrythmic Drugs
up: 596
---

# Disopyramide

Disopyramide is a Class IA antiarrhythmic drug used to treat specific cardiac rhythm abnormalities by modulating electrical conduction in the heart. Its pharmacological profile closely resembles that of Pharmacology/Jignotes/Cvs-Antiarrythmic Drugs/Quinidine, but it is distinguished by having a significantly more pronounced anticholinergic action.

> [!warning] Diagram Alert
> Flowchart illustrating the mechanism of Class IA antiarrhythmics on the cardiac action potential, showing sodium channel blockade and delayed repolarization

#### Mechanism of Action
*   **Primary Action:** It primarily acts by blocking the voltage-gated sodium channels in their open or activated/inactivated states.
*   **Electrophysiological Effects:** By limiting the conductance of [[sodium]] across the [[cell membrane]], it decreases the rate of phase 0 depolarization.
*   **Repolarization:** It delays repolarization, which effectively prolongs the action potential duration.

#### Pharmacokinetics
The pharmacokinetic profile of disopyramide involves both hepatic and renal handling, allowing for intermittent dosing through slow-release formulations.

| Parameter | Characteristic Details |
| :--- | :--- |
| **Absorption** | Well absorbed after oral administration. Bioavailability is >80%. |
| **Distribution** | [[Volume of distribution]] is approximately 0.8 L/kg. Plasma protein binding is 50-65% and is concentration-dependent. |
| **Metabolism** | Partly metabolized in the liver. |
| **Excretion** | Partly excreted in the urine in an unchanged form (~50%). Clearance is approximately 1.3 mL/min/kg. |
| **Half-life ($t_{1/2}$)** | Ranges from 4 to 10 hours. |
| **Peak Time** | Achieves peak plasma concentration around 2 hours post-administration. |
| **Therapeutic Range** | 2-5 Î¼g/mL. |

#### Therapeutic Uses
Despite its efficacy, disopyramide is less commonly used today as a first-line agent due to the risk of serious side effects and its proarrhythmic potential. Current indications include:
*   Treatment and suppression of [[Ventricular Arrythmias#Ventricular Arrhythmias|ventricular arrhythmias]].
*   Prevention of recurrent paroxysmal atrial fibrillation that is specifically triggered by vagal overactivity.

#### Dosage and Administration
*   **Standard Oral Dose:** 100-200 mg given every 6 hours.
*   **Sustained-Release (SR):** 400 mg given every 12 hours (allows for less frequent dosing and improved patient compliance).

#### Adverse Effects
The side effect profile of disopyramide is heavily dominated by its strong anticholinergic side effects. These include:
*   Dryness of mouth.
*   Blurring of vision.
*   [[Constipation]].
*   [[Urinary retention]], particularly hazardous in patients with underlying prostatic enlargement.
*   Precipitation of acute attacks of [[glaucoma]].
*   Like other Class IA agents, it carries a risk of serious proarrhythmic effects.

> **Mnemonic for Disopyramide Adverse Effects:**
> Remember that **DISO**pyramide makes body secretions **DIS**appear due to its strong anticholinergic properties:
> **A** - **A**ggravates glaucoma
> **B** - **B**lurred vision / **B**PH complications (urinary retention)
> **C** - **C**onstipation
> **D** - **D**ry mouth

#### Contraindications & Precautions
Due to its adverse effect profile, disopyramide must be used with extreme caution or avoided entirely in patients with:
*   [[Benign prostatic hyperplasia]] (due to the high risk of acute urinary retention).
*   Glaucoma (due to the risk of precipitating an attack).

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
