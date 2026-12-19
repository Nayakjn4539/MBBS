---
status: pending
tags: []
subject: Pediatrics
topic: Cardio-Vascular System Disorders
up: 349
---

# Rheumatic Mitral Stenosis

## Introduction and Epidemiology
- **Definition:** Obstruction to the flow of blood from the left atrium to the left ventricle during left ventricular diastole, caused by the sequelae of [[rheumatic fever]].
- It is a less common manifestation of rheumatic heart disease than mitral regurgitation in children.
- Juvenile rheumatic mitral stenosis (onset < 18 years) has been described in children as young as 5 years and is typically seen in regions with a high prevalence of [[rheumatic heart disease]] (RHD).
- Boys are twice as commonly affected as girls in the pediatric age group up to 12 years.

## Hemodynamics and Pathophysiology
- Diastolic obstruction across the mitral valve leads to increased left atrial pressure.
- The left atrium compensates by increasing its pressure and undergoing wall hypertrophy, but its capacity is limited because it is a thin-walled chamber.
- **Backward transmission of pressure:** The elevated left atrial pressure is transmitted to the pulmonary veins, leading to pulmonary capillary engorgement and pulmonary venous congestion (which produces [[Common Respiratory symptoms#Dyspnea|dyspnea]]).
- **Pulmonary changes:** The pulmonary arterial pressure increases in order to maintain the forward flow from the pulmonary artery into the left side of the heart.
- **Ventricular changes:** This leads to concentric right ventricular hypertrophy without an increase in the size of the right ventricular chamber, provided there is no associated [[tricuspid regurgitation]]. The overall heart size typically stays normal.
- **Forward flow:** In mild to moderate MS, forward flow remains normal. With severe obstruction, the forward flow through the mitral valve is reduced, leading to decreased [[cardiac output]], a small volume pulse, and cold extremities.

## Clinical Features
### Symptoms
- Dyspnea: This is the most common symptom, occurring on exertion or even at rest, depending on the severity of the obstruction.
- Cough and [[Common Respiratory symptoms#Hemoptysis|hemoptysis]].
- Paroxysmal nocturnal dyspnea and attacks of acute [[Hemodynamic Pulmonary Edema|pulmonary edema]].
- Atypical angina.
- Fatigue due to a decrease in systemic output.

### Physical Examination Signs
- **General and Pulses:**
  - Small volume pulse.
  - Cold extremities (in severe cases).
- **Right-Sided Congestion (if present):**
  - Engorged neck veins.
  - [[Jugular venous pulse]] (JVP): Shows prominent 'a' waves (or dominant 'v' waves if associated with tricuspid regurgitation).
  - Enlarged and tender liver (may have systolic pulsations if TR is present).
- **Respiratory System:**
  - Rales may be present, indicating pulmonary congestion in moderate to severe disease.
- **Cardiovascular System Examination:**
  - **Palpation:**
    - Normal sized heart.
    - Palpable first heart sound (tapping apex).
    - Apical diastolic thrill.
    - Parasternal impulse (due to right ventricular hypertrophy).
    - Palpable second heart sound (P2) at the 2nd left intercostal space.
  - **Auscultation:**
    - Accentuated/loud first heart sound (S1).
    - Normally split second sound (S2) with a loud pulmonary component (P2).
    - An opening snap of the mitral valve is best audible just medial to the apex.
    - **Murmur:** A delayed diastolic mitral murmur starts immediately after the opening snap, diminishes slightly in mid-diastole, and accentuates again at the end of diastole (late diastolic accentuation or presystolic accentuation).
    - *Note: The absence of late diastolic accentuation argues against the diagnosis of dominant MS*.

**Mnemonic to remember Auscultatory findings of MS: L-O-R-D**
- **L**oud S1
- **O**pening snap
- **R**umbling mid-diastolic murmur
- **D**iastolic (pre-systolic) accentuation

## Assessment of Severity
- **Clinical indicators of severe MS:**
  - The shorter the interval between the second heart sound and the opening snap (A2-OS interval), the more severe the mitral obstruction.
  - Presence of severe [[pulmonary arterial hypertension]].
  - *Note: The intensity and duration of the diastolic murmur do NOT correlate directly with severity; both mild and severe MS can produce very soft murmurs*. The duration of the murmur is dependent on the heart rate.
- **[[Atrial fibrillation]]** is considered rare in the pediatric age group.

> [!warning] Diagram Alert
> Phonocardiogram showing the relationship between the first heart sound, second heart sound, opening snap, and the mid-diastolic murmur with pre-systolic accentuation in Mitral Stenosis.

## Investigations
- **Electrocardiogram (ECG):**
  - Shows right axis deviation and right ventricular hypertrophy.
  - Evidence of P mitrale (indicating left atrial enlargement) is present.
- **Chest Radiograph (X-ray):**
  - Normal-sized heart overall.
  - Features of left atrial enlargement.
  - Signs of pulmonary venous hypertension and pulmonary arterial hypertension.
- **Echocardiography (Diagnostic Gold Standard):**
  - Shows decreased movement of the anterior mitral leaflet and paradoxical motion of the posterior leaflet.
  - Confirms left atrial enlargement and pulmonary arterial hypertension.
  - **2D Echo:** Identifies the narrowed mitral opening and accurately quantifies the mitral valve area.
  - **Doppler Echo:** Provides precise assessment of the transmitral pressure gradient.

## Differential Diagnosis
In pediatric patients, the differential diagnosis for similar presentations includes:
- Isolated congenital [[Heart Disease in Pregnancy#Mitral Stenosis|mitral stenosis]] (uncommon, and an opening snap is unusual in congenital cases).
- Cor triatriatum.
- Obstruction of individual pulmonary veins.
- Left atrial myxoma.

## Management
### Medical Management
- **Heart rate optimization:** Beta blockers or [[digoxin]] work equally well by reducing resting and exercise heart rates, which improves diastolic filling time.
- **Congestion relief:** Diuretics are useful to reduce pulmonary venous congestion.
- **Prophylaxis:** Continuous secondary prophylaxis (e.g., penicillin) to prevent further attacks of rheumatic fever is essential.

### Interventional and Surgical Management
- **Balloon mitral valvotomy (BMV) / Percutaneous trans-septal mitral commissurotomy (PTMC):**
  - This has largely replaced closed or open mitral commissurotomy as the treatment of choice for MS in children.
  - The procedure involves introducing a balloon through the femoral vein, crossing the atrial septum, and inflating it within the mitral valve to split the fused commissures.
  - Subvalvar pathologic abnormalities remain, meaning the mitral valve area does not completely normalize.
  - Long-term follow-up is mandatory due to the significant risk of restenosis.
  - A repeat BMV is an option for restenosis and helps postpone the need for open heart surgery.
- **Surgical Options:**
  - Closed mitral valvotomy (CMV) is an inexpensive and equally effective surgical alternative, but is seldom performed today.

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
