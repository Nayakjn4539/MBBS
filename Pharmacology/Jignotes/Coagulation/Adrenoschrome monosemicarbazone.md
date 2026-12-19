---
status: pending
tags: []
subject: Pharmacology
topic: Coagulation
up: 676
---

# Adrenoschrome monosemicarbazone

*Note: The provided sources only list Adrenochrome monosemicarbazone within the index related to coagulation and haemostatic agents, and note its chemical relative adrenaline as a controller of capillary oozing. The detailed pharmacological notes below are drawn from external medical expertise to provide a comprehensive and exam-ready answer.*

### **Adrenochrome Monosemicarbazone**

**Overview**
Adrenochrome monosemicarbazone (often referred to clinically as Carbazochrome) is a systemic haemostatic agent utilized primarily to manage bleeding originating from the microcirculation. It is an oxidation product of adrenaline, but importantly, it is devoid of any sympathomimetic properties. This means it does not cause vasoconstriction of larger vessels, nor does it elevate [[blood pressure]] or increase heart rate.

> [!warning] Diagram Alert
> flowchart illustrating the structural derivation of adrenochrome from adrenaline and its isolated action on capillary endothelial junctions without triggering the systemic sympathetic response or the coagulation cascade

### **Mechanism of Action**
Unlike traditional procoagulant drugs, it does not involve the coagulation cascade or stimulate [[Platelets|platelet aggregation]]. Its actions are localized purely to the structural integrity of the microvasculature:
*   **Capillary Stabilization:** It decreases capillary permeability and increases capillary resistance, preventing the leakage of blood into surrounding tissues.
*   **Vascular Retraction:** It promotes the retraction of severed or injured capillaries, physically plugging the bleeding points.
*   **Hemodynamic Isolation:** It selectively reduces bleeding time without altering fundamental coagulation parameters like clotting time, [[Abnormalities of Coagulation|prothrombin time]], or activated partial thromboplastin time. 

### **Pharmacological Profile**
| Feature | Characteristic |
| :--- | :--- |
| **Drug Class** | Systemic Haemostatic / Capillary active agent |
| **Origin** | Synthetic derivative (oxidation product) of adrenaline |
| **Effect on Coagulation** | None (Does not alter [[clotting factors]]) |
| **Effect on Hemodynamics** | None (No effect on [[cardiac output]] or systemic blood pressure) |

### **Clinical Indications**
Because of its highly specific mechanism of action, Adrenochrome monosemicarbazone is heavily favored in conditions presenting with capillary hemorrhage or increased capillary fragility:
*   **[[Etiology and Management of Epistaxis|Epistaxis]]** (Nosebleeds, particularly those not managed by local pressure).
*   **[[Hematuria]]** (Blood in urine of non-surgical capillary origin).
*   **Retinal hemorrhage** and intraocular oozing.
*   **Menorrhagia** (Heavy menstrual bleeding).
*   **Post-operative Oozing:** Specially utilized following surgeries that leave raw, oozing surfaces, such as [[tonsillectomy]], tooth extraction, or [[prostatectomy]].

### **Adverse Effects**
The drug has a high margin of safety and is generally very well-tolerated. Occasional, mild side effects may include:
*   Nausea and gastrointestinal distress
*   [[Hypersensitivity#Hypersensitivity Reactions|Hypersensitivity reactions]] like allergic skin rashes
*   Mild injection site pain (when administered via the intramuscular route)

### **Mnemonic**
To remember the key pharmacological features of Adrenochrome Monosemicarbazone, use the mnemonic **"CAPILLARY"**:
*   **C** - Controls capillary oozing
*   **A** - Adrenaline derivative (but NO sympathomimetic action)
*   **P** - Prevents capillary permeability
*   **I** - Ineffective on clotting factors
*   **L** - Local vascular retraction
*   **L** - Lowers bleeding time
*   **A** - Administered for epistaxis and minor surgeries
*   **R** - Raises capillary resistance
*   **Y** - Yields no hemodynamic changes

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
