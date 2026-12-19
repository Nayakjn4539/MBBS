---
status: pending
tags: []
subject: Physiology
topic: Physiology Of Olfaction
up: 1495
---
# Anosmia

### Definition and Terminology
**Anosmia** is defined as the complete absence or inability to detect odors. It is closely related to other olfactory dysfunctions, including:
*   **Hyposmia** (or hypesthesia): Diminished or decreased olfactory sensitivity.
*   **Hyperosmia**: Enhanced olfactory sensitivity, which is commonly observed in pregnant women.
*   **Dysosmia** (or **Parosmia**): A distorted or perverted sense of smell where normal odors are perceived differently, often unpleasantly. This is classically seen in uncinate seizures originating in the medial temporal lobe, which can present with an aura of a disagreeable odor like burning rubber. Poor dental hygiene can also cause dysosmia.

### Etiology and Pathophysiology
The causes of anosmia can be broadly categorized into conductive (obstructive) and sensorineural (neural damage) factors:

#### 1. Nasal and Sinus Disorders (Conductive)
*   **Common Cold and Respiratory Tract Infections:** The most frequent cause of temporary anosmia and hyposmia. 
*   **[[Nasal Polyps]]:** Benign growths that physically block odorants from reaching the [[olfactory epithelium]].
*   **Nasal Decongestants:** Prolonged or excessive use can lead to mucosal changes and subsequent olfactory loss.
*   **[[Atrophic Rhinitis]]:** Chronic inflammation causing thinning of the nasal mucosa.

#### 2. Trauma
*   **Head Trauma and Basal Skull Fracture:** Sudden movement of the brain within the skull (e.g., [[concussion]]) can cause a shearing force that tears the delicate, unmyelinated olfactory nerve fibers (cranial nerve I) as they pass through the cribriform plate of the ethmoid bone.

> [!warning] Diagram Alert
> Sagittal view of the nasal cavity showing the cribriform plate and the shearing of olfactory nerve fibers due to head trauma

#### 3. Tumors
*   Space-occupying lesions in the anterior cranial fossa, such as an **olfactory groove meningioma** or **[[neuroblastoma]]**, can compress or destroy the [[olfactory bulb]] and tracts.

#### 4. Neurodegenerative Diseases and Aging
*   **[[Alzheimer's Disease|Alzheimer disease]]:** Olfactory dysfunction is frequently one of the earliest clinical signs of this disease.
*   **Normal Aging:** Olfactory decline is heavily age-dependent. Up to 50% of individuals between 65 and 80 years, and >75% of individuals over 80 years old, experience impaired ability to identify smells.

#### 5. Congenital and Genetic Disorders
*   **Congenital Anosmia:** A rare condition where an individual is born entirely without the sense of smell due to developmental defects.
*   **[[Kallmann Syndrome]]:** A genetic condition characterized by anosmia combined with hypogonadotropic hypogonadism. 
    *   *Mechanism:* Normally, GnRH neurons develop in the nasal placode and migrate up the olfactory nerves into the Adrenal Gland during embryogenesis. Mutations (most commonly in the *KALIG1* gene on the X chromosome, which codes for a necessary adhesion molecule) prevent this migration. Thus, patients lack both smell and pubertal maturation.

### Clinical Presentation and Complications
*   **Loss of Danger Detection:** Individuals with anosmia cannot detect hazardous environmental cues, placing them at significant risk from gas leaks, fires, or ingesting spoiled food.
*   **Decreased Taste Sensitivity (Hypogeusia):** Because the perception of flavor relies heavily on retro-nasal olfaction, patients with anosmia almost universally complain of a profound reduction in the ability to taste food.

### Clinical Assessment of Olfaction
*   **Methodology:** Each nostril must be tested separately while the other is occluded, usually with the patient's eyes closed.
*   **Test Substances:** Familiar, non-irritating odors (e.g., peppermint oil, clove oil, coffee, or asafetida) are used. 
*   **Caution:** Strong, irritating odorants like [[ammonia]] must be strictly avoided because they stimulate the [[trigeminal nerve]] (cranial nerve V) pain fibers rather than the olfactory nerve, yielding a false-positive response for smell. 

### Treatment and Management
Management depends strictly on identifying whether the loss is temporary (conductive) or permanent (sensorineural).
*   **Temporary Anosmia:** Often resolves spontaneously if caused by simple infections (e.g., common cold). 
    *   **Medical Therapy:** Corticosteroids are highly effective at reversing olfactory loss secondary to nasal diseases and sinusitis. Antibiotics may be utilized to reduce inflammation surrounding nasal polyps.
    *   **Surgical Therapy:** Endoscopic removal of nasal polyps to restore the airway to the olfactory cleft.
*   **Permanent Anosmia:** Loss of smell due to severed olfactory nerves (trauma) or severe neurodegenerative damage is generally irreversible and permanent. 

---
### Memory Aid / Mnemonic
To remember the major causes of Anosmia, use the mnemonic **SMELL**:
*   **S**kull fracture (shearing at the cribriform plate)
*   **M**asses / Meningiomas (olfactory groove)
*   **E**lderly / Early Alzheimer's disease
*   **L**ocal mucosal blockages (colds, polyps, decongestants)
*   **L**ack of GnRH migration (Kallmann Syndrome)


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
