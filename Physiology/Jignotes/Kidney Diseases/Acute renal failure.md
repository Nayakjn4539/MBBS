---
status: pending
tags: []
subject: Physiology
topic: Kidney Diseases
up: 394
---


# Acute Renal Failure (ARF) / [[Acute Kidney Injury]] (AKI)

Acute Renal Failure (ARF), often referred to as severe Acute Kidney Injury (AKI), is defined as an abrupt loss of [[Renal Function Tests|renal function]] that develops rapidly over a period of days. It is primarily characterized by a significant decrease in urine output (oliguria or anuria) and the inability of the kidneys to excrete metabolic waste products, leading to their accumulation in the body.

> [!warning] Diagram Alert
> Flowchart classifying the three main pathophysiological categories of Acute Renal Failure: Prerenal, Intrinsic/Renal, and Postrenal, along with their primary triggers.

## Etiology (Causes)
The causes of Acute Renal Failure are classically divided into three major categories based on the anatomical location of the defect:

| Category | Description | Common Causes |
| :--- | :--- | :--- |
| **Prerenal** | Sudden reduction in renal blood flow leading to severe under-perfusion of the kidney. | - Hemorrhage / Hypovolemia<br>- Severe [[Epidemiology & control of acute diarrheal disease\|diarrhea]] or vomiting<br>- Burns<br>- [[Heart failure]]<br>- [[Renal Artery Stenosis]]<br>- Under-perfusion of the kidney |
| **Renal (Intrinsic)** | Direct damage to the kidney structures (tubules, glomeruli, or interstitium). | - [[Acute kidney Injury\|Acute tubular necrosis]] (ATN) / toxic or septic renal failure<br>- Glomerular diseases<br>- Interstitial kidney diseases<br>- **Rhabdomyolysis**: Muscle crushing releases [[myoglobin]] that blocks renal tubules<br>- **Hemolytic reactions**: Mismatched blood transfusions precipitate free [[hemoglobin]] in tubules |
| **Postrenal** | Sudden obstruction of urine outflow anywhere along the urinary tract. | - Kidney stones<br>- Kidney tumors<br>- Prostatic enlargement |

*Mnemonic to remember the broad categories of ARF causes:* **PRE-IN-POST** (Before the kidney, Inside the kidney, After the kidney).

## Clinical Features & Pathophysiological Manifestations
The abrupt failure of [[renal anatomy and Physiology#Glomerular Filtration|glomerular filtration]] and tubular function leads to a cascade of systemic issues:

*   **Fluid Imbalance:** 
    *   **Oliguria** or **Anuria** (drastically reduced or absent urine output).
    *   **[[Hemodynamic Pulmonary Edema|Pulmonary edema]]**: Occurs due to fluid retention combined with increased pulmonary capillary permeability.
*   **Electrolyte & Acid-Base Imbalances:**
    *   **[[Hyperkalemia]]**: **LIFE-THREATENING!** Decreased renal excretion causes potassium buildup, risking cardiac arrest in diastole.
    *   **[[Metabolic acidosis]]**: Failure to excrete acid loads. Often presents with Kussmaul respiration (deep, rapid breathing).
    *   **Hypocalcemia**: Occurs due to decreased renal production of active vitamin D ([[1,25-dihydroxycholecalciferol]]).
*   **[[Uremia]] (Accumulation of Uremic Toxins):**
    *   Causes anorexia, nausea, and vomiting.
    *   Neurological signs: Apathy, confusion, muscle twitching, hiccoughs, fits (seizures), and eventually [[coma]].
*   **Hematological Alterations:**
    *   **[[Definition and Classification of Anemia|Anemia]]**: Due to decreased [[erythropoietin]] production and potential hemolysis.
    *   **Bleeding tendencies**: Uremia causes [[platelet dysfunctions]] and disturbances in the coagulation cascade, often leading to spontaneous gastrointestinal hemorrhage.

## Management and Treatment
Management of Acute Renal Failure requires emergency resuscitation and strict follow-up care to stabilize the patient and allow the kidneys time to recover.

### 1. Emergency Management of Hyperkalemia
This is the most critical first step to prevent fatal [[cardiac arrhythmias]]. 
*   **Calcium gluconate**: Administer 10 mL of 10% solution IV to stabilize the myocardial resting membrane potential.
*   **[[Insulin]] and [[Glucose]]**: Administer IV (e.g., 5 units of insulin + 50 mL of 50% glucose). Insulin facilitates the rapid entry of potassium into the cells, immediately lowering plasma K+ levels. Glucose combats insulin-induced hypoglycemia.
*   **[[Sodium bicarbonate]]**: Given IV to correct the accompanying metabolic acidosis and further shift potassium intracellularly.

*Mnemonic for Acute Hyperkalemia Treatment:* **CIGS**
**C**alcium gluconate (Stabilizes heart)
**I**nsulin (Shifts K+ into cells)
**G**lucose (Prevents hypoglycemia)
**S**odium bicarbonate (Corrects acidosis)

### 2. Hemodynamic & Fluid Optimization
*   **Restore Blood Volume:** In prerenal ARF (hypovolemic shock), rapid infusion of blood, plasma, or isotonic saline is required.
*   **Monitor Central Venous Pressure (CVP):** Essential to guide fluid therapy and prevent fluid overload.
*   **Fluid Balance:** After initial resuscitation, strict intake/output monitoring is required. Fluid intake must precisely equal urine output to prevent edema.

### 3. Treatment of the Underlying Cause
*   Remove surgical obstructions for postrenal ARF (e.g., stones, tumors).
*   Aggressive treatment of infections/sepsis (control infection promptly).
*   Manage conditions like Acute tubular necrosis.

### 4. Renal Replacement Therapy (Dialysis)
Considered in extreme or refractory cases. Indications include severe uremia, uncontrollable hyperkalemia, and severe metabolic acidosis. Modalities include:
*   Intermittent hemodialysis
*   Hemofiltration
*   Intermittent hemodiafiltration
*   [[Peritoneal dialysis]]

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
