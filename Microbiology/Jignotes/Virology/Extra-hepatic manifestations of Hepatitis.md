---
status: pending
tags: []
subject: Microbiology
topic: Virology
up: 207
---

# Extra-hepatic manifestations of Hepatitis

### Extra-hepatic Manifestations of [[Viral Hepatitis B and C\|Hepatitis B Virus]]

Based on the provided virology data, extra-hepatic complications are predominantly and classically characterized in infections caused by the **Hepatitis B virus (HBV)**. These manifestations can occur concurrently with the prodromal phase of acute hepatitis or manifest progressively during [[Hepatitis B|chronic hepatitis B]] infection. 

#### Pathogenesis of Extra-Hepatic Damage
The extra-hepatic manifestations of HBV are primarily immune-mediated rather than caused by direct viral cytotoxicity.
*   **Mechanism of Injury:** Driven by the formation and deposition of circulating **immune complexes** (specifically, HBsAg bound to anti-HBsAg antibody).
*   **Immune Activation:** Upon deposition in various tissues (such as the skin, joints, blood vessels, and kidneys), these immune complexes trigger the activation of the **[[complement system]]**, which leads to localized tissue inflammation and damage.
*   **Prevalence:** These immune-mediated extra-hepatic damages are observed in approximately **10% to 20%** of all HBV-infected patients.

#### Clinical Presentations

**1. Serum Sickness-Like Syndrome**
*   This syndrome develops in 5–10% of patients, generally during the prodromal phase before the onset of frank jaundice.
*   *Key Features:*
    *   **[[Arthritis]]**: Joint inflammation, pain, and stiffness.
    *   **Rash**: Various dermatological eruptions.
    *   **[[Angioedema]]**: Swelling of the deeper layers of the skin, often around the face and lips.

**2. Renal Manifestations**
*   Renal injury is directly linked to the lodging of large immune complexes within the renal glomeruli.
*   *Key Features:*
    *   **[[Hematuria]]**: Presence of red blood cells in the urine.
    *   **[[Proteinuria]]**: Excess protein excretion in the urine.
    *   **[[Glomerulonephritis#Acute Glomerulonephritis|Acute glomerulonephritis]] (AGN)**: Acute, immune-mediated inflammation of the kidney glomeruli.

**3. Vascular Manifestations**
*   **[[Polyarteritis nodosa]] (PAN)**: A severe form of systemic vasculitis affecting medium-sized muscular arteries. It is intrinsically linked to HBV infection and causes ischemic tissue damage across multiple organ systems.

> [!warning] Diagram Alert
> Flowchart demonstrating the pathogenesis of extra-hepatic manifestations starting from HBV infection -> HBsAg/anti-HBsAg immune complex formation -> complement activation -> tissue specific damage (joints, skin, kidneys, blood vessels)

#### Summary of Extra-Hepatic Complications

| Affected System | Specific Manifestation | Underlying Mechanism |
| :--- | :--- | :--- |
| **Systemic/Musculoskeletal** | Serum sickness-like syndrome, Arthritis | Immune complex deposition |
| **Dermatological** | Rash, Angioedema | Immune complex deposition in subcutaneous tissue |
| **Renal** | Hematuria, Proteinuria, Acute glomerulonephritis | Glomerular immune complex deposition |
| **Vascular** | Polyarteritis nodosa | Vascular immune complex deposition in medium-sized arteries |

*Mnemonic to easily remember the extra-hepatic manifestations of HBV:*
**"SHARP"**
*   **S**erum sickness-like syndrome
*   **H**ematuria
*   **A**rthritis / **A**ngioedema
*   **R**ash
*   **P**olyarteritis nodosa / **P**roteinuria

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
