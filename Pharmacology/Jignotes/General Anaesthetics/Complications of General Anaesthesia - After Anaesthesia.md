---
status: pending
tags: []
subject: Pharmacology
topic: General Anaesthetics
up: 392
---

# Complications of General Anaesthesia - After Anaesthesia

### Complications of General Anaesthesia - After Anaesthesia (Postoperative)

The period immediately following the cessation of general anaesthesia requires vigilant monitoring as the patient transitions back to consciousness. Postoperative complications range from minor discomforts to severe, life-threatening emergencies affecting multiple organ systems. 

Here is a funny and easy-to-remember mnemonic to recall the major post-anaesthetic complications:
> **Mnemonic: SNAP COME**
> **S**edation (persisting) / **S**hivering
> **N**erve palsies / **N**ausea & Vomiting
> **A**telectasis
> **P**neumonia
> **C**ognitive defects
> **O**rgan toxicities (liver, kidney)
> **M**ucus plugging
> **E**mergence delirium

> [!warning] Diagram Alert
> flowchart showing the classification of postoperative complications by organ system

#### 1. Gastrointestinal Complications
*   **Postoperative nausea and vomiting (PONV):** This is one of the most common and distressing complaints following surgery. It is mediated by the action of anaesthetics on the chemoreceptor trigger zone and the brainstem vomiting center.
    *   *Management/Prevention:* Emesis can be minimized by avoiding [[nitrous oxide]] and using [[propofol]] for the induction of anaesthesia, as propofol possesses inherent antiemetic properties.
    *   Pharmacological prevention includes the use of antiemetics such as 5-HT3 antagonists (e.g., [[ondansetron]]), [[droperidol]], [[metoclopramide]], and [[dexamethasone]].

#### 2. Central Nervous System (CNS) Complications
*   **Persisting sedation:** Patients may experience prolonged sedation and impaired psychomotor function leading to lethargy and an inability to protect their airway immediately after surgery.
*   **Emergence delirium:** Characterized by vivid dreams, hallucinations, irrational behavior, and extreme agitation upon waking. It is classically associated with the use of ketamine.
    *   *Prevention:* The administration of [[benzodiazepines]] (like [[Barbiturates and Benzodiazepines|midazolam]] or [[Anticonvulsants#Diazepam|diazepam]]) as premedicants or adjuncts significantly reduces the incidence of emergence delirium.
*   **Cognitive defects:** Patients, especially the elderly, may experience prolonged cognitive impairment or excess cognitive decline after extended periods of general anaesthesia.

#### 3. Respiratory Complications
Prolonged anaesthesia depresses mucociliary function and respiratory drive, predisposing the patient to airway issues:
*   **Mucus plugging:** Thickened secretions can occlude the airways.
*   **[[Atelectasis]]:** Collapse of the expanded lung tissue (alveoli) resulting from poor ventilation, immobility, or blockage by mucus.
*   **[[Pneumonia]]:** Postoperative pneumonia (often secondary to [[aspiration pneumonia]] or prolonged atelectasis) is a severe complication that requires prophylactic care and early recognition.

#### 4. Organ Toxicities
*   **Hepatotoxicity:** Postoperative liver damage is most notoriously associated with [[halothane]] (termed "halothane hepatitis"). It occurs primarily in susceptible individuals, typically after repeated exposures to the anaesthetic. 
*   **Nephrotoxicity:** Kidney damage can occur secondary to the metabolism of certain halogenated anaesthetics (such as methoxyflurane and enflurane), which release nephrotoxic fluoride ions. 

#### 5. Physical and Musculoskeletal Complications
*   **Nerve palsies:** These occur due to faulty positioning of the unconscious patient on the operating table. Because the patient cannot feel pain or adjust their posture during surgery, sustained pressure or stretching can lead to peripheral nerve injuries.
*   **Postoperative shivering:** Frequently observed in the early recovery period. It increases oxygen consumption and metabolic demand. Historically, it is associated with volatile agents like halothane.

### Summary of Postoperative Complications and Management

| Organ System | Specific Complication | Implicated Agents / Causes | Preventative / Management Strategy |
| :--- | :--- | :--- | :--- |
| **Gastrointestinal** | Postoperative nausea and vomiting | Various anaesthetics; Nitrous oxide | Antiemetics (e.g., Ondansetron); Use Propofol |
| **Central Nervous System** | Emergence delirium | Ketamine | Premedicate with Benzodiazepines |
| **Central Nervous System** | Persisting sedation | Overdose or slow clearance of general anaesthetics | Monitor airway; wait for redistribution/metabolism |
| **Respiratory** | Atelectasis & Pneumonia | Mucus plugging, prolonged anaesthesia | Pulmonary hygiene, respiratory therapy |
| **Hepatic** | Hepatotoxicity | Halothane | Avoid repeated halothane exposure |
| **Renal** | Nephrotoxicity | Methoxyflurane, Enflurane | Avoid in patients with existing renal issues |
| **Peripheral Nervous System** | Nerve palsies | Faulty patient positioning | Careful padding and positioning during surgery |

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
