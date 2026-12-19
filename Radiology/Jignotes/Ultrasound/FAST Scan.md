---
status: pending
tags: []
subject: Radiology
topic: Ultrasound
up: 44
---

# FAST Scan

# Focused Assessment with Sonography for Trauma (FAST)

**Core Concept and Principle**
The FAST scan is a rapid, bedside Point-of-Care Ultrasound (POCUS) performed in the emergency room, primarily for patients involved in major trauma such as road traffic accidents. Its central goal is to non-invasively detect free fluid—typically hemoperitoneum (blood in the peritoneal cavity) or pericardial effusion—which appears as anechoic or hypoechoic (black/dark) areas on the scan.

### Standard FAST Protocol (The 4 Classic Views)
The standard FAST examination systematically sweeps the most dependent areas of the abdomen and pericardium where fluid is most likely to collect due to gravity and anatomical boundaries.

*Mnemonic to remember the 4 views:* **S**uper **R**apid **L**ife **S**aver
*   **S**ubxiphoid
*   **R**ight Upper Quadrant
*   **L**eft Upper Quadrant
*   **S**uprapubic

| Standard View | Anatomical Target & Clinical Significance |
| --- | --- |
| **Subxiphoid View** | <ul><li>Visualizes the heart and pericardial sac.</li><li>Crucial for ruling out pericardial effusion and impending cardiac tamponade.</li></ul> |
| **Right Upper Quadrant (RUQ) View** | <ul><li>Examines the hepatorenal recess.</li><li>**Best view** to visualize Morrison’s Pouch.</li><li>This is the most sensitive area for early detection of intraperitoneal free fluid in a supine patient.</li></ul> |
| **Left Upper Quadrant (LUQ) View** | <ul><li>Examines the perisplenic and splenorenal areas.</li><li>Identifies fluid accumulating around the spleen, which is the most commonly injured solid organ in blunt abdominal trauma.</li></ul> |
| **Suprapubic View** | <ul><li>Evaluates the pelvis (rectovesical pouch in males or Pouch of Douglas in females).</li><li>As the most dependent part of the peritoneal cavity, fluid preferentially accumulates here.</li></ul> |

### eFAST (Extended FAST)
The standard FAST protocol has been expanded to include the thoracic cavity, creating the **eFAST**. This is essential for rapidly diagnosing life-threatening chest injuries.

*   **Posterior Dependent Thorax:** Scanned to rule out **Hemothorax** (fluid/blood pooling at the back of the chest cavity).
*   **Anterior Non-Dependent Thorax:** Scanned to rule out **Pneumothorax** (air rising to the front of the chest cavity).

**Key Ultrasound Findings in Pneumothorax:**
Air is the enemy of ultrasound, but its presence creates specific artifactual changes. When a pneumothorax is present, the eFAST will show:
1.  **Absence of Pleural Sliding:** The normal "shimmering" movement of the visceral and parietal pleura sliding against each other during respiration is lost.
2.  **Absence of Comet-Tail Artifacts (B-Lines):** These vertical echogenic lines normally rule out a pneumothorax; their absence is highly suspicious.
3.  **Stratosphere Sign:** On M-mode (Motion-mode), the normal "seashore sign" (granular appearance of moving lung tissue) is replaced by straight horizontal parallel lines (the stratosphere or barcode sign), indicating entirely stationary air.

### Clinical Management Algorithm Based on FAST
The outcome of the FAST scan directly dictates the next step in trauma resuscitation, heavily dependent on the patient's hemodynamic status (blood pressure and heart rate).

1.  **Perform eFAST** as the first investigation in the emergency room.
2.  **Evaluate Hemodynamic Status:**
    *   **Unstable Patient + Positive FAST:** The presence of a hemoperitoneum in a patient with shock or instability mandates immediate surgical intervention. Proceed directly to an **Emergency Exploratory Laparotomy**.
    *   **Stable Patient (Positive or Negative FAST):** If the patient's vitals are stable, proceed to a **Contrast-Enhanced CT (CECT) of the Abdomen**. CECT is the absolute Investigation of Choice (IOC) for definitively identifying solid organ injuries, vascular leaks, and assessing the exact grade of trauma.

### Diagnostic Value, Advantages, and Limitations

**Advantages:**
*   **High Specificity:** For detecting hemoperitoneum in unstable patients, the sensitivity ranges from 80-100%, and specificity approaches 100%.
*   **Rapid and Non-Invasive:** Conducted concurrently with primary resuscitation without removing the patient from the trauma bay.

**Limitations & Pitfalls to Remember:**
*   **Cannot Rule Out All Injuries:** The absence of detected hemoperitoneum *does not* definitively exclude severe injury.
*   **Poor Parenchymal Evaluation:** Ultrasound is weak at directly detecting damage to the solid organ tissue itself (parenchymal injury sensitivity is only 40-80%). 
*   **Blind Spots:** It cannot accurately evaluate retroperitoneal injuries.
*   **Technical Hindrances:** The scan can be severely obstructed or rendered impossible by surgical emphysema (subcutaneous air), extensive bowel gas, or thick bandages and dressings over the trauma sites.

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
