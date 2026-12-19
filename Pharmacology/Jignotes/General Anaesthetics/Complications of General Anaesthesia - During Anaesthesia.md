---
status: pending
tags: []
subject: Pharmacology
topic: General Anaesthetics
up: 391
---

# Complications of General Anaesthesia - During Anaesthesia

The complications occurring during the intraoperative period under general anaesthesia can be life-threatening and require constant monitoring by the anaesthetist. These complications can be broadly classified by the physiological systems they affect.

#### 1. Respiratory System Complications
*   **Respiratory depression and hypercarbia:** Due to the abolition of ventilatory reflexes. This requires continuous monitoring and ventilatory assistance.
*   **Apnoea:** Transient or prolonged cessation of breathing.
*   **Airway obstruction:** Often due to the falling back of the tongue in an unconscious patient or improper intubation.

#### 2. Cardiovascular System (CVS) Complications
*   **Hypotension:** A significant fall in [[blood pressure]] caused by generalized vasodilation and direct depression of the myocardium.
*   **[[Cardiac arrhythmias]]:** Irregular heart rhythms which can be precipitated by the anaesthetic agents, [[hypoxia]], or sympathetic stimulation. 
*   **[[Cardiac arrest]] / Asystole:** Complete cessation of cardiac activity, representing a severe medical emergency.

#### 3. Airway and Gastrointestinal Tract (GIT) Complications
*   **Laryngospasm and [[asphyxia]]:** Spasmodic closure of the vocal cords, restricting the airway.
*   **Aspiration:** Regurgitation and inhalation of acidic gastric contents, which can lead to severe [[aspiration pneumonia]] or chemical pneumonitis. 
*   **Increased secretions:** Excessive salivation and respiratory secretions combined with depressed mucociliary function in the respiratory tract.

#### 4. Central Nervous System (CNS) Complications
*   **Awareness:** A terrifying complication where the patient retains conscious perception and recall of events and pain during the surgery. This typically occurs due to excessively light planes of anaesthesia.
*   **[[Seizures|Convulsions]] and delirium:** Excitatory neurological effects, twitching, or seizures, generally associated with certain i.v. anaesthetics.

#### 5. Thermoregulatory Complications
*   **[[Hypothermia]]:** A drop in body temperature (below 36°C). It is extremely common due to the cool operating room environment, administration of cold i.v. fluids, anaesthetic-induced vasodilation (promoting heat loss), and a lowered basal metabolic rate.
*   **[[Malignant hyperthermia]]:** A rare, genetically determined, life-threatening condition triggered by halogenated anaesthetics (e.g., [[halothane]]) and depolarizing muscle relaxants (e.g., succinylcholine). It causes a massive, uncontrolled increase in skeletal muscle oxidative metabolism, leading to severe hyperthermia, muscle rigidity, [[metabolic acidosis]], and [[tachycardia]]. It is treated promptly with intravenous dantrolene.

> [!warning] Diagram Alert
> flowchart showing the pathogenesis and management of malignant hyperthermia during general anaesthesia

### Summary Table of Intraoperative Complications

| System/Category | Specific Complications |
| :--- | :--- |
| **Respiratory** | Respiratory depression, hypercarbia, apnoea |
| **Cardiovascular** | Hypotension, cardiac arrhythmias, asystole |
| **Airway/GIT** | Laryngospasm, aspiration pneumonia, excessive salivation, reduced mucociliary function |
| **Neurological** | Intraoperative awareness, convulsions, delirium |
| **Thermoregulatory** | Hypothermia, Malignant hyperthermia |

### Mnemonic for Intraoperative Complications

To easily remember the complications occurring during general anaesthesia, use the mnemonic **CRASH HALO**:

*   **C** - **C**ardiac arrhythmias and arrest
*   **R** - **R**espiratory depression
*   **A** - **A**spiration of gastric contents
*   **S** - **S**alivation and secretions (increased)
*   **H** - **H**ypotension and Hypothermia
*   **H** - **H**yperthermia (Malignant)
*   **A** - **A**wareness during surgery
*   **L** - **L**aryngospasm
*   **O** - **O**ver-excitation (Convulsions/Delirium)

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
