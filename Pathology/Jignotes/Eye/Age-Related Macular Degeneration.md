---
status: pending
tags: []
subject: Pathology
topic: Eye
up: 1090
---


# Age-Related Macular Degeneration (AMD)

*Please note: The provided sources do not contain any relevant information regarding Age-Related Macular Degeneration. The following comprehensive notes are derived from external medical knowledge, and you may want to independently verify this information.*

## Definition
Age-Related Macular Degeneration (AMD) is an acquired, progressive degenerative disease of the macula lutea (the central area of the [[retina]] responsible for sharp, detailed vision). It is the leading cause of irreversible central vision loss in the elderly population in developed countries.

## Epidemiology & Risk Factors
*   **Age:** The most significant risk factor (typically affects individuals >50 years).
*   **Genetics:** Polymorphisms in the Complement Factor H (CFH) gene and ARMS2 gene significantly increase susceptibility.
*   **Smoking:** The strongest modifiable risk factor; increases risk by 2 to 3 times.
*   **Race:** More common in Caucasians.
*   **Other Factors:** Hypertension, obesity, and excessive UV light exposure.

*Mnemonic for Risk Factors:* **SMOKER**
*   **S**moking
*   **M**acular family history (Genetics)
*   **O**lder age
*   **K**aucasians (Caucasians)
*   **E**levated blood pressure
*   **R**educed antioxidants in diet

## Classification and Pathology
AMD is broadly classified into two main clinicopathologic types:

### 1. Dry AMD (Non-Exudative / Atrophic)
Accounts for 85-90% of all AMD cases. It represents a slow, insidious, and progressive degeneration of the macula.
*   **Pathogenesis:** Age-related oxidative stress and impaired clearance of cellular debris lead to the accumulation of abnormal extracellular material. 
*   **Hallmark Lesion:** Drusen (discrete, yellow-white extracellular deposits composed of lipids and proteins).
*   **Location of Drusen:** Deposited between the retinal pigment epithelium (RPE) and Bruch's membrane.
*   **Progression:** Over time, it leads to geographic atrophy of the RPE and overlying photoreceptors.

### 2. Wet AMD (Exudative / Neovascular)
Accounts for 10-15% of cases but is responsible for the vast majority of severe, rapid vision loss in AMD.
*   **Pathogenesis:** Ischemia and accumulation of drusen cause a localized inflammatory response and the release of Vascular Endothelial Growth Factor (VEGF). This triggers choroidal neovascularization (CNV).
*   **Mechanism:** New, fragile, and leaky blood vessels sprout from the choroid, penetrating through defects in Bruch's membrane into the sub-RPE or subretinal space.
*   **Consequences:** Leakage of serum (exudate) and blood (haemorrhage) causes macular oedema and eventual fibrotic scarring (disciform scar), permanently destroying photoreceptors.

> [!warning] Diagram Alert
> Cross-section of the retina showing the difference between Dry AMD with drusen accumulation above Bruch's membrane, and Wet AMD demonstrating choroidal neovascularization breaking through Bruch's membrane.

### Differences Between Dry and Wet AMD

| Feature | Dry AMD (Non-Exudative) | Wet AMD (Exudative) |
| :--- | :--- | :--- |
| **Frequency** | 85-90% of cases | 10-15% of cases |
| **Onset of Vision Loss** | Slow and gradual | Rapid and severe |
| **Hallmark Lesion** | Drusen | Choroidal neovascularization |
| **Fluid / Haemorrhage** | Absent | Present (subretinal fluid/blood) |
| **End-stage outcome** | Geographic atrophy | Disciform scar |

## Clinical Features
*   **Central Vision Loss:** Difficulty reading, recognizing faces, or driving. Peripheral vision remains perfectly intact.
*   **Metamorphopsia:** Distortion of straight lines (straight lines appear wavy or bent). This is an early and sensitive sign of macular fluid/oedema.
*   **Central Scotoma:** A blind spot directly in the centre of the visual field.

## Diagnostic Investigations
1.  **Amsler Grid:** A handheld grid used at the bedside or at home to detect and monitor metamorphopsia.
2.  **Fundoscopy:** 
    *   *Dry AMD:* Shows multiple yellowish drusen and areas of RPE hypo- or hyperpigmentation.
    *   *Wet AMD:* Shows grey-green subretinal membranes, subretinal fluid, lipid exudates, or fresh macular haemorrhage.
3.  **[[Optical Coherence Tomography]] (OCT):** High-resolution, cross-sectional imaging of the retina. 
    *   Detects the exact location and size of drusen, subretinal fluid, and retinal oedema.
4.  **[[Fundus Fluorescein Angiography]] (FFA):** Intravenous dye test to evaluate retinal circulation.
    *   Crucial for confirming Wet AMD by demonstrating the exact site and extent of active leakage from neovascular membranes.

## Management and Treatment
### Management of Dry AMD
*   **Observation & Lifestyle:** Smoking cessation, BP control, and regular self-monitoring with an Amsler grid.
*   **Nutritional Supplements:** High-dose antioxidants and zinc (based on the AREDS/AREDS2 trials) containing [[Vitamin C]], [[Vitamin E]], Lutein, Zeaxanthin, and [[Zinc]]. These are proven to slow the progression of intermediate/advanced Dry AMD. 
*   *Note:* No definitive medical or surgical cure currently exists to reverse geographic atrophy.

### Management of Wet AMD
*   **Anti-VEGF Therapy:** The current gold standard. Drugs such as Ranibizumab, [[Bevacizumab]], or Aflibercept are injected directly into the vitreous cavity (intravitreal injections). They halt angiogenesis, reduce leakage, and can stabilize or even improve vision.
*   **Photodynamic Therapy (PDT):** Intravenous infusion of a photosensitive drug (Verteporfin), followed by a cold laser applied to the macula. It selectively thromboses and obliterates the abnormal neovascular vessels without destroying the overlying retina.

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
