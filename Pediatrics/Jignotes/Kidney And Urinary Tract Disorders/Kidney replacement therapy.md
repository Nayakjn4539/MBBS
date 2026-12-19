---
status: pending
tags: []
subject: Pediatrics
topic: Kidney And Urinary Tract Disorders
up: 371
---
# Kidney replacement therapy

### Indications for Kidney Replacement Therapy
The decision to initiate Kidney Replacement Therapy (KRT) depends on whether the kidney injury is acute or chronic. 

**Acute Dialysis in [[Acute Kidney Injury]] (AKI)**
Dialysis should begin early to prevent life-threatening complications. Indications include:
*   Persistent [[hyperkalemia]] (>6.5 mEq/L)
*   Cumulative fluid overload exceeding 10% of body weight
*   Uremic encephalopathy
*   Severe [[metabolic acidosis]] (bicarbonate <10–12 mEq/L)
*   Severe [[hyponatremia]] (<120 mEq/L) or [[hypernatremia]]

**Chronic Dialysis in [[Chronic Kidney Disease]] (CKD)**
*   Initiation is considered when the glomerular filtration rate (GFR) falls below 12 mL/min/1.73 m2 and is strongly recommended when GFR is <8 mL/min/1.73 m2.
*   Clinical well-being takes precedence over GFR numbers. The presence of fluid overload, [[Systemic hypertension|hypertension]], gastrointestinal symptoms, growth retardation, and neurological consequences of [[uremia]] influence the decision to initiate RRT.
*   While chronic dialysis is life-sustaining, it is inferior to [[kidney transplantation]].

### Modalities of Kidney Replacement Therapy

#### [[Peritoneal Dialysis]] (PD)
Peritoneal dialysis utilizes the peritoneal membrane for solute exchange and water transfer. 

**Acute Peritoneal Dialysis**
*   **Advantages**: Widely available, inexpensive, technically easy to perform even in neonates, and does not require vascular access or sophisticated equipment. It is the initial choice in sick and unstable infants.
*   **Procedure**: Access is achieved bedside using a rigid catheter or a soft single-cuff Tenckhoff catheter. The dialysate fluid (prewarmed) is infused at 30–50 mL/kg, left to dwell for 30–60 minutes, and then drained.
*   **Prescription details**: Commercially available dialysates are lactate-based with 1.7% dextrose. Dextrose is increased to 2.5–3% for faster ultrafiltration in fluid overload. Potassium is omitted in initial cycles to correct hyperkalemia.
*   **Complications**: Bacterial peritonitis (most important), abdominal pain, hemorrhage, inadequate drainage, [[Diabetes Mellitus|hyperglycemia]], [[hypokalemia]], and protein losses. Rigid catheters carry a high risk of infection if used beyond 48-72 hours.

**Chronic Peritoneal Dialysis**
*   Done via a surgically tunneled double-cuff Tenckhoff catheter.
*   Can be manual (ambulatory PD) or device-assisted (cyclic PD).
*   **Advantages over Hemodialysis**: Home-based therapy without hospital visits, less restriction on fluid and caloric intake, better control of hypertension, and maintained hematocrit. Success relies heavily on family motivation.

#### Hemodialysis (HD)
Highly efficient for correcting fluid and electrolyte abnormalities but requires skilled nursing and expensive equipment.

**Acute Hemodialysis**
*   Unsuited for patients with hemodynamic instability, bleeding tendencies, or in young children with difficult vascular access.
*   **Complications**: Hemodynamic instability, autonomic instability, dialyzer reactions, and dialysis disequilibrium syndrome.

**Chronic Hemodialysis**
*   Usually performed in a hospital setting for 3–4 hours per session, 3 sessions/week.
*   **Access**: Requires a double lumen catheter in a central vein (internal jugular vein preferred) or an arteriovenous fistula/graft.
*   Blood is circulated through an extracorporeal circuit containing a hollow fiber dialyzer (artificial kidney). Requires systemic heparinization for anticoagulation.

#### Continuous Kidney Replacement Therapies (CKRT)
CKRT provides extracorporeal blood purification continuously over 24 hours/day, allowing precise ultrafiltration and slow solute clearance.
*   **Modalities**: Continuous venovenous hemofiltration (CVVH), continuous venovenous hemodialysis (CVVHD), continuous venovenous hemodiafiltration (CVVHDF), and slow continuous ultrafiltration (SCUF).
*   **Indications**: Preferred in hemodynamically unstable patients with AKI secondary to major surgery, burns, [[heart failure]], and [[septic shock]].
*   **Disadvantages**: High cost, requirement for trained personnel, and bleeding risks due to anticoagulation.
#### Sustained Low Efficiency Dialysis (SLED)
A hybrid treatment that merges the benefits of CKRT with the feasibility of HD.
*   Performed daily for an extended but limited period (6–12 hours) using low blood and dialysate flow rates.
*   Achieves volume targets while minimizing the costs and technical complexities of CKRT.
#### Kidney Transplantation
The treatment of choice and desired form of therapy for children with end-stage kidney disease (ESKD).
*   **Benefits**: Associated with significant survival advantage, decreased hospitalization risks, normal physical activity/schooling, and improved quality of life compared to chronic dialysis.
*   **Immunosuppression**: Requires lifelong therapy combining a calcineurin inhibitor (cyclosporin, [[tacrolimus]]), a purine synthesis inhibitor ([[azathioprine]], [[mycophenolate mofetil]]), and prednisone.
*   **Prognosis**: Allograft survival varies between 10 and 20 years, with better long-term survival achieved using live donors compared to deceased donors.

> [!warning] Diagram Alert
> Comparison table of dialysis modalities for kidney injury

| Features | Peritoneal dialysis | Hemodialysis | Sustained low efficiency dialysis | Continuous kidney replacement therapy |
| :--- | :--- | :--- | :--- | :--- |
| **Availability; ease of performance** | ++ | + | + | – |
| **Technical expertise required** | – | ++ | ++ | ++ |
| **Vascular access required** | – | + | + | + |
| **Anticoagulation required** | – | + | + | ++ |
| **Slow and continuous removal of fluid and toxins without disequilibrium** | + | – | + | ++ |
| **Rapid clearance of toxins, fluid** | – | ++ | – | + |
| **Achieve desired fluid removal** | +/– | + | + | ++ |
| **Feasible in hemodynamically unstable patients** | + | – | + | + |
| **Cost** | – | + | + | ++ |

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
