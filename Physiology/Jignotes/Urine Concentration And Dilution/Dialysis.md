---
status: pending
tags: []
subject: Physiology
topic: Urine Concentration And Dilution
up: 358
---

# Dialysis

### Overview of Dialysis

Dialysis is a form of renal replacement therapy utilized in patients with severe [[acute renal failure]] or [[Chronic renal failure|end-stage renal disease]] (ESRD). When the kidneys are completely anuric or have been removed, patients can be kept alive and in reasonable health for months to years using these techniques. 

The primary objectives of dialysis are to:
*   Remove small dialyzable molecules and metabolic waste products (e.g., urea, creatinine, urate) that cause [[uremia]].
*   Correct acid-base changes (e.g., [[metabolic acidosis]]).
*   Normalize plasma electrolyte concentrations (e.g., treating [[hyperkalemia]]).
*   Remove excess fluid to restore fluid volume balance.

### Types of Dialysis

**1. Hemodialysis (The Artificial Kidney)**
In hemodialysis, a patient's blood is pumped through an extracorporeal artificial kidney. 
*   Blood is separated from a carefully formulated dialyzing fluid (dialysate) by an artificial semipermeable membrane.
*   Small molecules diffuse from the blood, down their concentration gradients, into the dialyzing fluid.
*   **Mass transfer:** Along with simple diffusion of solutes, a hydrostatic pressure can be applied to force fluid and solutes across the membranes in a process known as **hemofiltration** or **bulk flow**.

**2. [[Peritoneal Dialysis]]**
*   The peritoneal membrane lining the abdominal cavity acts as the natural dialyzing membrane.
*   Several liters of a defined dialysis solution are introduced directly into the abdominal cavity.
*   Small molecules in the blood diffuse across the highly vascularized peritoneal membrane into the solution. 
*   The waste-rich fluid is then iteratively removed, discarded, and replaced with fresh solution.

---

### Mechanics of the Artificial Kidney

The artificial kidney relies on continuous or intermittent flow of blood from an artery or vein, through the dialyzer, and back into a vein. 
*   **Volume & Flow:** The total amount of blood in the artificial kidney at any one time is usually less than 500 mL. The blood flow rate can reach several hundred milliliters per minute.
*   **Surface Area:** The total diffusion surface area of the semipermeable membrane ranges between 0.6 and 2.5 m².
*   **Anticoagulation:** Because blood exposed to artificial surfaces will quickly clot, a small amount of [[heparin]] is continuously infused into the blood as it enters the dialyzer to prevent coagulation.

> [!warning] Diagram Alert
> Schematic showing the principles of dialysis with an artificial kidney, illustrating blood flowing in one direction, dialysate flowing in the opposite direction (counter-current), separated by a semipermeable membrane, with a bubble trap and heparin infusion site.

---

### Composition of the Dialyzing Fluid

The concentrations of ions and other substances in the dialyzing fluid are distinctly different from normal or uremic plasma. They are specifically adjusted to create concentration gradients that cause the appropriate movement of water and solutes *out* of the blood and into the dialysate.

*   **Absent Substances:** There is no [[phosphate]], urea, urate, sulfate, or [[Routine urine analysis|creatinine]] in the dialyzing fluid. Because these substances are present in high concentrations in uremic blood, they diffuse rapidly into the dialyzing fluid and are eliminated.
*   **Electrolyte Balancing:** The concentration of [[potassium]] is kept low (e.g., 1.0 mEq/L) in the dialysate to draw excess potassium out of the uremic plasma (which often runs dangerously high, e.g., 7 mEq/L). 

| Constituent | Normal Plasma | Uremic Plasma | Dialyzing Fluid |
| :--- | :--- | :--- | :--- |
| **Na⁺** (mEq/L) | 142 | 142 | 133 |
| **K⁺** (mEq/L) | 5 | 7 | 1.0 |
| **Ca²⁺** (mEq/L) | 3 | 2 | 3.0 |
| **Cl⁻** (mEq/L) | 107 | 107 | 105 |
| **HCO₃⁻** (mEq/L) | 24 | 14 | 35.7 |
| **HPO₄²⁻** (mEq/L) | 3 | 9 | 0 |
| **Urea** (mg/dL) | 26 | 200 | 0 |
| **Creatinine** (mg/dL) | 1 | 6 | 0 |
| **Urate⁻** (mEq/L) | 0.3 | 2 | 0 |

---

### Effectiveness and Limitations of Dialysis

**Clearance Rates:**
The effectiveness of the artificial kidney is expressed using the concept of renal clearance (the amount of plasma completely cleared of a substance per minute). 
*   Most artificial kidneys can clear urea from the plasma at a rate of 100 to 225 mL/min. 
*   By comparison, two normal kidneys together have a urea clearance of only about 70 mL/min. 
*   Despite this rapid clearance rate during the procedure, the artificial kidney is typically only used for 4 to 6 hours a day, three times a week. Therefore, the *overall* long-term plasma clearance is considerably limited compared to continuous normal kidney function.

**Endocrine Limitations:**
Dialysis completely fails to replace the endocrine functions of the kidney. 
*   Normally, the kidneys secrete [[erythropoietin]], which drives red blood cell production. 
*   Dialysis patients suffer from severe anemia due to lost endogenous erythropoietin, requiring the administration of exogenous erythropoiesis-stimulating agents (e.g., recombinant human erythropoietin) to correct the anemia.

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
