---
status: pending
tags: []
subject: Anesthesia
topic: Airway Management
up: 18
---

# Nasopharyngeal Airway

# Nasopharyngeal Airway (NPA)

The nasopharyngeal airway, also commonly known as a nasal trumpet, is a soft, flexible tube inserted through the nostrils. Its primary function is to maintain a patent air passage between the tongue and the posterior pharyngeal wall, preventing the collapse of the velopharynx and soft tissues that often occurs due to the loss of upper airway muscle tone during sedation or general anesthesia. 

### Anatomy and Sizing
Proper sizing and placement are crucial for the safe and effective use of a nasopharyngeal airway. The airway passes directly through the nasal cavity and extends down just above the epiglottis. 

*   **Length Estimation:** The correct length can be estimated by measuring the distance from the patient's nares (nostril) to the meatus of the ear. 
*   **Comparison to Oral Airways:** Nasal airways generally need to be approximately 2 to 4 centimeters longer than an oral airway for the same patient.
*   **Depth Principle:** The tube must be long enough to successfully bypass the nasopharynx, but it must remain short enough so that the distal tip rests above the glottis without passing into the larynx or esophagus.
*   **Standard Sizes:** Typical adult sizes range from 6.5 mm to 8.5 mm internal diameter, which corresponds to 28 French to 36 French.

### Advantages and Clinical Indications
The nasopharyngeal airway offers several distinct clinical advantages over the oropharyngeal airway, making it a valuable tool in specific perioperative scenarios.

*   **Better Tolerance in Lighter Anesthesia:** Because it does not stimulate the gag reflex as aggressively as an oral airway, the NPA is significantly better tolerated by awake patients, patients emerging from anesthesia, or those under lighter levels of sedation.
*   **Protection of Dentition:** Using a nasal airway eliminates the risk of the patient biting down on a hard plastic device, thereby decreasing the likelihood of dental trauma during emergence.
*   **Facilitation of Mask Ventilation:** When a patient is obstructing during bag-mask ventilation, the placement of an NPA provides a clear conduit for air, mitigating the effects of nasal obstruction and allowing positive pressure to reach the lungs.

### Insertion Technique and Pearls
Proper insertion technique minimizes patient discomfort and significantly reduces the risk of iatrogenic trauma.

1.  **Preparation:** Always heavily lubricate the exterior of the nasal airway before insertion. Using a lidocaine-containing lubricant is particularly helpful to provide topical local anesthesia and improve patient tolerance.
2.  **Mucosal Vasoconstriction:** To minimize the risk of significant nasal bleeding (epistaxis), the nasal mucosa should ideally be pre-treated with a vasoconstrictive nasal spray, such as phenylephrine or oxymetazoline (Afrin), prior to insertion.
3.  **Advancement:** Gently insert the tube into the selected naris and advance it carefully along the floor of the nasal passage, perpendicular to the face.

### Contraindications and Risks
While generally safe, the nasopharyngeal airway carries specific risks and absolute/relative contraindications that must be evaluated prior to placement.

*   **Basilar Skull Fractures:** This is a major contraindication. In patients with severe midfacial trauma, Le Fort II or III fractures, or basilar skull fractures (often presenting with clinical signs like Raccoon eyes), there is a grave risk that the airway tube could inadvertently enter the cranial vault, causing direct brain injury and increasing the risk of intracranial infection and meningitis. Nasal airways must be avoided if possible in traumatic brain injury patients with suspected skull base fractures.
*   **Coagulopathy and Bleeding Disorders:** The nasal mucosa is highly vascular. NPAs should be inserted with extreme caution, or completely avoided, in patients who are anticoagulated, thrombocytopenic, or have other coagulation abnormalities due to the high risk of severe epistaxis.
*   **Pregnancy:** Pregnant patients experience significant capillary engorgement and mucosal edema of the upper respiratory tract. This makes the tissue highly friable, rendering them prone to bleeding, so nasal instrumentation should be avoided if possible.
*   **Enlarged Adenoids:** NPAs are relatively contraindicated in children with prominent adenoid hypertrophy, as insertion can traumatize this lymphoid tissue and cause severe bleeding.

### Memory Aid: The B A C O N Mnemonic
To easily remember the critical contraindications and cautions for Nasopharyngeal Airways during exams, think of **B A C O N**:

*   **B**asilar skull fractures (Risk of intracranial insertion)
*   **A**denoids (Enlarged in children, risk of trauma)
*   **C**oagulopathy (Risk of severe epistaxis)
*   **O**bstruction / Osmotic engorgement (Pregnancy-induced mucosal edema making tissue friable)
*   **N**asal fractures / Severe midfacial trauma

### Summary Table: Nasopharyngeal vs. Oropharyngeal Airways

| Feature | Nasopharyngeal Airway (NPA) | Oropharyngeal Airway (OPA) |
| :--- | :--- | :--- |
| **Insertion Route** | Through the nares, along the floor of the nasal passage. | Through the mouth, following the curvature of the tongue. |
| **Sizing Method** | Distance from nares to the meatus of the ear. | Distance from the angle of the mouth to the angle of the mandible (or tragus). |
| **Patient Tolerance** | Well tolerated in awake, semi-awake, or lightly anesthetized patients. | Poorly tolerated in awake patients; stimulates strong gag reflex and laryngospasm. |
| **Major Complications** | Epistaxis <br> • Trauma to adenoids <br> • Intracranial placement in skull base fractures. | Dental trauma <br> • Pushing tongue posteriorly if sized incorrectly <br> • Gagging. |
| **Special Preparation** | Requires lubrication (e.g., lidocaine jelly) <br> • Benefits from vasoconstrictor spray (oxymetazoline/phenylephrine). | May require a tongue depressor during insertion <br> • Does not routinely require topical vasoconstrictors. |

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
