---
status: Done
tags: []
subject: Forensic Medicine
topic: Identification
up: 39
---

# Superimposition and Facial Reconstruction

### Superimposition of Skull

**Definition**
Superimposition is a forensic technique used to establish identity by comparing the **skull** of an unknown deceased person with the **photograph** of a known missing person (ante-mortem photograph). It is primarily used to determine if the skull *could* belong to the person in the photograph.

**Principle**
The technique is based on the anatomical relationship between the soft tissues of the face and the underlying bony structure of the skull. Specific anatomical landmarks on the skull must align with corresponding features on the face in the photograph.

**Prerequisites**
1.  An unknown skull with the mandible (lower jaw).
2.  A good quality **ante-mortem photograph** of the missing person (preferably showing teeth or a distinct smile).
3.  All soft tissues must be removed from the skull before the procedure.

**Methods of Superimposition**
1.  **Photographic Superimposition:**
    *   A life-size negative of the face from the photograph is prepared.
    *   A life-size negative of the skull is prepared.
    *   The two negatives are superimposed by aligning characteristic anatomical points.
    *   The combined image is printed on bromide paper for analysis.
2.  **Video Superimposition:**
    *   Uses two video cameras: one focused on the skull, the other on the photograph.
    *   An electronic video mixer blends the images on a single screen to check for alignment.
    *   This allows for easier adjustment of the skull's orientation (fade-in/fade-out technique).
3.  **Computer-Assisted Superimposition:**
    *   Digitized images of the skull and photograph are manipulated using software to check for matching contours and landmarks.

**Procedure**
1.  The skull (with mandible attached) is fixed on an adjustable stand.
2.  The camera is positioned to match the **angle**, **distance**, and **perspective** seen in the original photograph.
3.  The images are scaled so that the dimensions (e.g., distance between pupils) match.
4.  The alignment of specific anatomical landmarks is checked.

**Points of Comparison (Landmarks)**
The following points must coincide for a positive match:
*   **Nasion:** Root of the nose.
*   **Prosthion/Alveolar margins:** Upper jaw line.
*   **Gnathion:** Tip of the chin.
*   **Ectocanthion:** Outer corners of the eyes/orbits.
*   **Auditory meatus:** Position of the ear.
*   **Teeth:** If visible in the photo, the dental pattern is the most significant identification feature.

> [!warning] Diagram Alert
> diagram showing the landmarks used in skull superimposition, such as Nasion, Prosthion, and Gnathion

**Medico-legal Significance**
*   **Negative Value (Exclusion):** If the landmarks **do not** tally, it can be conclusively said that the skull **does not** belong to the person in the photograph. This is the most scientifically robust use of the technique.
*   **Positive Value (Inclusion):** If the contours and landmarks tally, it is **corroborative evidence**. It suggests the skull *could* be that of the person, but it is not absolute proof (as two individuals might have morphologically similar skull dimensions). It must be supported by other data like DNA fingerprinting or dental records.

---

### Facial Reconstruction (Physiognomic Restoration)

**Definition**
Facial Reconstruction is a technique used to recreate the likeness of an individual's face from their skeletal remains (skull) when no ante-mortem photograph is available or when the identity is completely unknown. The aim is to produce a face that can be recognized by the public or family members.

**Types**
1.  **Sculptural (3D):** Building a three-dimensional bust using clay or plasticine over the skull (or a cast of the skull).
2.  **Artistic (2D):** Creating a sketch or drawing of the face based on the skull's features (facial and profile views).
3.  **Computerized (3D Modeling):** Using software to digitally apply muscles and skin over a scanned model of the skull.

**Principle**
*   The reconstruction relies on average **tissue thickness data**.
*   The thickness of soft tissues (skin, fat, muscle) varies at different anatomical points on the skull based on **age**, **sex**, and **race**.

**Procedure**
1.  **Preparation:** The skull is cleaned, and a cast is usually made to avoid damaging the original evidence.
2.  **Markers:** Tissue depth markers (pegs) are glued to specific anthropological landmarks on the skull (e.g., forehead, cheeks, chin) corresponding to the average tissue thickness for that demographic.
3.  **Modeling:**
    *   Artificial eyes are placed in the orbits.
    *   Modeling clay is applied to connect the markers, simulating muscles and skin.
    *   The nose, ears, and lips are approximated based on bony structures (e.g., the width of the nose is roughly determined by the width of the nasal aperture).
4.  **Finishing:** Hair, eyebrows, and skin tone are added, though these are often speculative unless trace evidence (hair strands) was found with the body.

> [!warning] Diagram Alert
> illustration of a skull with tissue depth markers/pegs placed at various landmarks for facial reconstruction

**Medico-legal Importance**
*   It is primarily an **investigative tool** rather than a definitive method of identification.
*   Images or busts are released to the media (newspapers, TV) in hopes that someone recognizes the individual.
*   If a tentative identity is established through recognition, it must be confirmed by scientific methods like Forensic Odontology or DNA analysis.

---

### Mnemonic for Superimposition Landmarks
To remember the key alignment points:
**"Nose, Eyes, Teeth, Chin"**
*   **Nose:** Nasion/Nasal aperture.
*   **Eyes:** Orbits/Pupillary distance.
*   **Teeth:** Dental alignment (if visible).
*   **Chin:** Mandible contour/Gnathion.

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
