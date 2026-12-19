---
status: pending
tags: []
subject: Pediatrics
topic: Important Medical Procedures
up: 567
---

### Nasogastric Tube Insertion

#### Indications
The insertion of a Nasogastric Tube (NG tube) is performed for both diagnostic and therapeutic purposes in pediatric patients:
*   **Nutritional Support:** Administration of Enteral Nutrition or Medications in unconscious, obtunded, or anorexic children.
*   **Decompression:** Gastrointestinal Decompression to relieve pressure in conditions like Intestinal Obstruction or post-abdominal Trauma.
*   **Gastric Emptying:** [[Gastric Lavage]] in cases of Upper Gastrointestinal Bleeding or specific Toxin Ingestion.
*   **Pre/Post-Operative Care:** Drainage of Gastric Content prior to or following surgical procedures.

#### Contraindications
Insertion must be avoided or performed under strict endoscopic or fluoroscopic guidance in the following scenarios:
*   **Absolute/High-Risk Contraindications:** Suspected Basilar Skull Fracture (high risk of the tube entering the Cranial Cavity), severe [[Maxillofacial Trauma]].
*   **Gastrointestinal Contraindications:** Esophageal Obstruction, Esophageal Perforation.
*   **Caustic/Thermal Injuries:** Recent Corrosive Ingestion or Thermal Injuries to the nose, oropharynx, esophagus, or stomach (blind insertion increases the risk of Perforation; must be placed endoscopically if required).

#### Equipment Required
*   Appropriate size Nasogastric Tube (with a radiopaque green line if an X-ray is required).
*   Appropriate size Sterile Gloves.
*   Cleaning Agent for the nasal area.
*   Water-soluble Lubricant (e.g., K-Y Jelly).
*   5 mL and 20 mL Syringes.
*   Stethoscope for auscultation.
*   Litmus Paper or pH reaction chart.
*   Adhesive Plaster or tape.

#### Nasogastric Tube Sizing by Age
| Patient Age/Category | Recommended Tube Size |
| :--- | :--- |
| Preterm Neonates / Neonates | 5-8 Fr (or 6CH feeding tube) |
| Infants (up to 1 year) | 5-8 Fr |
| 1-year-old child | 10 Fr |
| Older Children | 8-12CH |
| Teenagers | 14-16 Fr |

> [!warning] Diagram Alert
> anatomical landmarks for measuring the length of a nasogastric tube before insertion

#### Procedure Steps
1.  **Preparation:** Introduce yourself to the patient and parents, explaining the procedure fully. [[Sedation]] is rarely needed. 
2.  **Positioning:** Keep the child's head straight, facing the roof. In Infants and obtunded children, place them supine with the head turned to one side.
3.  **Measurement:** Estimate the length of the tubing to be inserted by measuring the distance from the Nostril to the angle of the Jaw (or earlobe) posteriorly, and then vertically down to the mid-xiphoid-umbilicus point (Epigastrium).
4.  **Lubrication and Preparation:** Straighten the curved tube, check its patency with a syringe, and apply a water-soluble Lubricant to the measured length to facilitate atraumatic passage. Clean the Nostril.
5.  **Insertion:** Grasp the tube 5-6 cm from the distal end. Pass the tube gently and smoothly through the Nasal Passage along the floor of the nose. Ensure its natural curve is pointing downward to easily bypass the bend of the Posterior Pharynx. 
6.  **Troubleshooting during insertion:** Do not push forcibly if you encounter resistance. Discontinue temporarily if the child coughs, gags, or if the tube emerges from the Mouth (coiling in the [[Pharynx]]). Coughing or pulling by the patient may indicate inadvertent Tracheal Intubation.

#### Confirmation of Placement
Verifying the correct position of the tip in the Stomach is critical before introducing any fluids or feeds:
*   **Auscultation:** Attach a 5 mL syringe filled with air to the proximal end. Depress the plunger rapidly while listening with a Stethoscope over the Epigastrium (not the chest) for a gurgling sound.
*   **Aspiration and pH Testing:** Aspirate the Gastric Content and test it with Litmus Paper or a pH chart. It should be acidic if correctly placed in the Stomach.
*   **Radiological Confirmation:** If in doubt, use a Chest X-ray or abdominal X-ray to confirm the position of the radiopaque line of the tube.
*   **Securing:** Once placement is confirmed, secure the tube to the ipsilateral cheek or nose using Adhesive Plaster.

#### Complications and Pitfalls
*   **Misplacement:** Entering the Cranial Cavity in the presence of an undiagnosed Basilar Skull Fracture.
*   **Respiratory Trauma:** Tracheal Intubation leading to [[Hypoxia]] or [[Aspiration Pneumonia]].
*   **Local Trauma:** Nasal Trauma, Pharyngeal Trauma, or bleeding, especially if too large a tube is forcefully advanced.
*   **Gastrointestinal Trauma:** Esophageal Perforation or Stomach Perforation, highly risky in patients with pre-existing Caustic Injuries or Thermal Injuries.
*   **Reflexes:** Triggering severe gag reflexes leading to [[Vomiting]].
*   **Coiling:** The tube may coil silently in the Pharynx without resistance and exit through the Mouth.

---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
