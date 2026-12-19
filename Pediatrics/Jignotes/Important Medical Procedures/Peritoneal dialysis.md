---
status: pending
tags: []
subject: Pediatrics
topic: Important Medical Procedures
up: 578
---

### **Peritoneal Dialysis**

Peritoneal dialysis (PD) is a highly effective modality of renal replacement therapy used for the management of [[acute kidney injury]] and [[Chronic renal failure|end-stage renal disease]]. This technique utilizes the highly vascularized peritoneum as a semi-permeable dialysis membrane, allowing plasma to equilibrate with an appropriately formulated dialysate driven by a concentration and osmotic gradient.

#### **Indications**
*   **Acute Kidney Injury (AKI):** Indicated when there are life-threatening complications such as persistent [[hyperkalemia]] (>6.5 mEq/L), severe [[metabolic acidosis]] (bicarbonate <10–12 mEq/L), cumulative fluid overload exceeding 10% of body weight, or uremic encephalopathy.
*   **Neonatal and Pediatric AKI:** It is technically easier, widely available, and inexpensive, making it the initial renal replacement therapy of choice in sick and hemodynamically unstable infants and neonates.
*   **Resource Limitations:** Preferred when hemodialysis or continuous kidney replacement therapy are unavailable, technically difficult (e.g., lacking vascular access), or contraindicated.
*   **Chronic Kidney Disease (CKD):** Used as chronic peritoneal dialysis for long-term home-based management of end-stage renal disease, avoiding the need for frequent hospital visits and allowing better preservation of hematocrit and [[blood pressure]].

#### **Contraindications**
*   *Relative/Absolute:* Recent abdominal surgery or cardiothoracic surgery.
*   Presence of a diaphragmatic peritoneal-pleural fistula.
*   Fecal or fungal [[peritonitis]].
*   Abdominal wall cellulitis or severe omphalitis.

#### **Types of Peritoneal Dialysis**
*   **Acute PD:** Performed intermittently or continuously at the bedside using a rigid acute PD catheter or a soft single-cuff Tenckhoff catheter.
*   **Chronic PD:** Performed as chronic ambulatory peritoneal dialysis (CAPD) or cyclic peritoneal dialysis (CCPD) using a surgically placed, double-cuff Tenckhoff catheter.

#### **Procedure and Prescription (Acute PD)**
1.  **Preparation:** The [[urinary bladder]] is emptied prior to the procedure. The abdomen is cleansed with chlorhexidine and betadine and properly draped under strict aseptic precautions. Appropriate [[sedation]] and local anesthesia (e.g., 1% [[lidocaine]]) are administered. 
2.  **Cannulation:** An 18–22 gauge cannula is inserted in the midline below the umbilicus or lateral to the rectus abdominis muscle (two-thirds the distance between the umbilicus and the anterior superior iliac spine).
3.  **Priming the Cavity:** About 20–30 mL/kg (or up to 50 mL/kg) of pre-warmed peritoneal dialysis fluid is infused until the flanks appear full.
4.  **Catheter Insertion:** The cannula is removed, and a rigid catheter is inserted using a trocar. Once a "give away" sensation is felt and fluid returns freely, the catheter tip is guided into the left iliac fossa. The catheter is secured with a purse-string suture.
5.  **Cycle Mechanics:**
    *   *Inflow:* Fluid is infused rapidly over approximately 5 minutes.
    *   *Dwell Time:* The dialysate remains in the peritoneal cavity for 20–40 minutes (up to 60 minutes) to allow solute and fluid exchange.
    *   *Drainage (Outflow):* The fluid is drained using a siphon effect into a drainage bag.
6.  **Monitoring:** Acute manual PD requires constant supervision of inflow, dwell, and drain times, alongside strict recording of exchange volumes and net ultrafiltration. Serum electrolytes and [[Blood glucose homeostasis|blood sugar]] are monitored every 6–12 hours.

> [!warning] Diagram Alert
> illustration of a peritoneal dialysis setup showing the peritoneal cavity, dialysis solution bag, indwelling catheter, and drainage bag demonstrating the osmotic exchange process

#### **Dialysate Composition**
*   **Base Fluid:** Commercially available dialysates are lactate-based.
*   **Osmotic Agent:** Standard fluids contain a dextrose concentration of 1.7%. In patients with severe fluid overload, the dextrose concentration is increased to 2.5–3% to facilitate a faster rate of ultrafiltration.
*   **Potassium Management:** [[Potassium]] is strictly omitted for the first 5–10 cycles to enable the rapid correction of hyperkalemia. Subsequently, 3 mEq/L of potassium chloride is added to the dialysate to prevent [[hypokalemia]].
*   **Temperature:** Dialysis fluid must be pre-warmed to body temperature to prevent severe [[hypothermia]], especially in neonates.

#### **Complications**
*   **Infectious:** Bacterial peritonitis is the most significant and frequent complication. The risk of infection is exceedingly high if rigid polyurethane catheters are left in place beyond 48–72 hours; therefore, they should be removed or replaced by soft silastic catheters if prolonged therapy is required.
*   **Mechanical/Procedural:** 
    *   Mild hemorrhage is common during rigid catheter placement. 
    *   Abdominal pain due to distension or improper catheter tip positioning.
    *   Inadequate drainage secondary to decreased bowel motility or catheter malposition.
    *   Fluid leak around the exit site, which can be managed by reducing the exchange volume or placing a suture.
    *   Rarely, bowel perforation or injury to other viscera.
*   **Metabolic:** [[Diabetes Mellitus|Hyperglycemia]] (due to high dextrose absorption), hypokalemia, [[hypernatremia]], and substantial protein losses.
*   **Respiratory:** Sudden distention of the peritoneal cavity by large dialysate volumes may cause respiratory embarrassment or apnea, particularly in premature neonates.

#### **Comparison of Renal Replacement Therapies**

| Feature | Peritoneal Dialysis | Hemodialysis | Continuous Kidney Replacement Therapy |
| :--- | :--- | :--- | :--- |
| **Availability / Ease of performance** | Highly available, easy (+) | Limited (+) | Very limited (-) |
| **Technical expertise required** | Low (-) | High (++) | Very High (++) |
| **Vascular access required** | No (-) | Yes (+) | Yes (+) |
| **Anticoagulation required** | No (-) | Yes (+) | Yes (++) |
| **Rapid clearance of toxins/fluid** | Slow (-) | Rapid (++) | Moderate (+) |
| **Use in hemodynamically unstable patients** | Feasible (+) | Poorly tolerated (-) | Highly tolerated (+) |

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
