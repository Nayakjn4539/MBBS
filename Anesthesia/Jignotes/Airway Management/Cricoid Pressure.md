---
status: pending
tags: []
subject: Anesthesia
topic: Airway Management
up: 26
---

# Cricoid Pressure

# Cricoid Pressure (Sellick Maneuver)

## Overview and Core Purpose
The **Sellick Maneuver**, commonly known as cricoid pressure, is a vital technique utilized during a Rapid Sequence Induction (RSI). The primary goal of this maneuver is to prevent the passive regurgitation of gastric contents into the pharynx, thereby avoiding catastrophic pulmonary aspiration during the vulnerable period between the loss of consciousness and the successful inflation of an endotracheal tube (ETT) cuff. 

## Anatomical Basis and Mechanism
The maneuver relies on the unique anatomy of the **cricoid cartilage**. 
*   **The Ring Structure:** Unlike the thyroid cartilage or tracheal rings, the cricoid cartilage forms a complete, uninterrupted, and incompressible cartilaginous ring.
*   **The Mechanism:** By applying firm, downward (posterior) external pressure on the anterior cricoid cartilage, the underlying upper esophagus is compressed and occluded against the rigid cervical vertebrae. 
*   **Identification:** To locate the cricoid cartilage, palpate the neck starting at the sternal notch and slide your fingers cephalad (upward) until you feel a cartilage that is wider and higher than the tracheal rings below it. The superior border of the cricoid cartilage demarcates the inferior border of the cricothyroid membrane.

## Indications: Who Needs Cricoid Pressure?
Cricoid pressure is indicated for patients who are at a significantly increased risk of regurgitation and aspiration. 

*Mnemonic to remember aspiration risks:* **D.O.P.E.R.S.**
*   **D** - **D**iabetic gastroparesis (delayed gastric emptying)
*   **O** - **O**besity (increased intra-abdominal pressure and altered gastroesophageal angle)
*   **P** - **P**regnancy (especially third trimester due to progesterone-induced sphincter relaxation and physical compression by the gravid uterus)
*   **E** - **E**mergency surgeries (assumed full stomach)
*   **R** - **R**eflux (symptomatic Gastroesophageal Reflux Disease / GERD or Hiatus Hernia)
*   **S** - **S**tuffed stomach (recent heavy meal or intestinal obstruction)

## Step-by-Step Procedure
Proper execution is critical. Incorrect application can either fail to protect the airway or actively harm the patient.

1.  **Preparation:** The patient is optimally positioned (sniffing position) and preoxygenated with 100% oxygen.
2.  **Awake Application (The Setup):** An assistant identifies the cricoid cartilage using the thumb and index finger. Before the induction drug takes effect, a gentle pressure of **10 Newtons (N)** (approximately 1 kg or 2.2 lbs) is applied. This alerts the patient and prevents startling.
3.  **Induction and Escalation:** As the rapid-acting induction agent (e.g., propofol, ketamine) and neuromuscular blocking agent (e.g., succinylcholine, rocuronium) are administered and the patient loses consciousness, the pressure is increased to **30 Newtons (N)** (approximately 3 kg or 7 pounds). 
4.  **Maintenance:** *Crucial Step!* The pressure must be maintained continuously without release during direct laryngoscopy and intubation.
5.  **Release:** Cricoid pressure is *only* released after the endotracheal tube is confirmed to be in the trachea (via capnography and bilateral breath sounds) and the ETT cuff is fully inflated.

## Controversies and Drawbacks
While cricoid pressure has been a standard of care for decades, its true efficacy is heavily debated in modern anesthesiology.

*   **Anatomical Displacement:** Magnetic Resonance Imaging (MRI) studies have demonstrated that the esophagus is frequently lateral to the cricoid cartilage, rather than directly posterior. Consequently, downward pressure may merely displace the cricoid laterally rather than compressing the esophagus effectively. *Note: Some counter-studies suggest the hypopharynx is what actually gets compressed, keeping the maneuver theoretically sound.*
*   **Sphincter Relaxation:** Paradoxically, applying cricoid pressure can cause reflex relaxation of the lower esophageal sphincter (LES), which might actually favor regurgitation.
*   **Impeding the View:** Improperly applied cricoid pressure can distort laryngeal anatomy, worsening the laryngoscopic view and making mask ventilation or intubation significantly more difficult.

*Clinical Pearl:* If cricoid pressure impedes oxygenation, ventilation, or your view of the glottis during a difficult intubation, **release the pressure immediately**. Airway establishment always trumps theoretical aspiration protection.

## Complications and Contraindications

| Condition / Complication | Rationale and Clinical Impact |
| :--- | :--- |
| **Active Vomiting** | **Absolute Contraindication:** If a patient actively vomits while cricoid pressure is applied, the high pressure against an occluded esophagus can cause **esophageal rupture** (Boerhaave syndrome), which carries a massive mortality risk. |
| **Cervical Spine Trauma** | **Relative Contraindication:** Downward force on the cricoid cartilage can cause posterior displacement of unstable cervical vertebrae, risking spinal cord injury. |
| **Laryngeal Trauma** | **Relative Contraindication:** Applying pressure to an already fractured or traumatized larynx can cause complete airway obstruction or exacerbate the injury. |
| **Difficult Airway** | **Risk:** Can worsen visualization of the glottis during laryngoscopy or make rescue face-mask ventilation impossible. |
| **Foreign Body in Upper Airway** | **Contraindication:** Pressure may drive the object deeper into the airway or completely occlude a partially open airway. |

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
