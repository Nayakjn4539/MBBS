---
status: pending
tags: []
subject: Pediatrics
topic: Important Medical Procedures
up: 569
---

# Capillary blood

### Capillary Blood Sampling (Heel Prick)

Capillary blood sampling via a heel prick is a fundamental and frequently performed procedure to obtain blood samples in neonates and young infants. It provides arterialized capillary blood for various bedside and laboratory investigations.

#### Indications
*   **Routine Blood Tests**: Useful for measuring [[Diagnosis of Respiratory Illness#Blood Gas Analysis|blood gas analysis]], [[bilirubin]], [[glucose]], and hematocrit levels in newborns.
*   **Microanalysis**: Suitable for tests requiring minimal blood volumes (approx. 50 microlitres per drop).
*   **Screening**: Blood can be collected directly onto filter papers for chromatography and neonatal metabolic screening.

#### Equipment Required
*   Alcohol swabs.
*   Thin layer of petroleum jelly (optional, based on local cross-infection policies).
*   Sterile lancet or spring-loaded lancing device.
*   Capillary tubes or blood collection bottles.
*   Warm towel or cotton wad.

#### Choice of Site
*   **Neonates and Infants**: The fleshy sides of the heel are the safest and most appropriate sites. 
*   **Older Children**: The side of the thumb, big toe, or ear lobe can be utilized.
*   *Crucial Warning*: Never puncture the midline or central portion of the heel, nor the sole of the foot, to avoid penetrating the underlying calcaneus bone.

> [!warning] Diagram Alert
> Recommended sites for neonatal capillary blood sampling showing safe hatched areas on the medial and lateral sides of the plantar surface of the heel

#### Procedure
1.  **Preparation**: Ensure the extremity is warm. Prewarm the infant’s heel using a cotton wad soaked in warm water (around 40°C) or a hot towel to increase blood flow. *Avoid using excessively hot water as the thin neonatal skin is highly susceptible to thermal injury*.
2.  **Asepsis**: Clean the chosen area with an alcohol swab and allow it to dry completely.
3.  **Skin Modification (Optional)**: Applying a thin layer of petroleum jelly can make the blood bead up, facilitating easier collection.
4.  **Incision**: Use a sterile lancet or an automatic lancing device to make a puncture approximately 2 mm deep. A single vertical prick or a small slit is usually sufficient.
5.  **Sampling Technique**: 
    *   Wipe away the very first drop of blood.
    *   Obtain the sample by alternately squeezing and releasing the calf muscles. 
    *   *Do not squeeze the heel directly*, as this can cause tissue damage and alter sample integrity.
6.  **Collection**: Let the blood drip into the collection bottles or draw it up into capillary tubes. Ensure a fast flow and use siliconised tubes if possible to minimize cell damage.

#### Complications and Disadvantages
*   **Bone Injury**: Puncturing the midline can strike the calcaneus, leading to severe complications like osteomyelitis or necrotizing chondritis.
*   **Dermatological**: Formation of calcified nodules on the heel.
*   **Sample Artifacts (False Values)**:
    *   **Hemolysis**: Caused by mechanical trauma (e.g., squeezing the heel, frothing, or drying of the sample). This results in falsely elevated bilirubin and [[potassium]] levels.
    *   **Falsely High Glucose**: Occurs if the alcohol from the swab has not completely dried before puncture.
    *   **Inaccurate Blood Gases**: Poor blood flow or excessive squeezing can yield inaccurate pCO2 and pO2 values.

> **Mnemonic for Heel Prick Complications:**
> Think **CHOPS**
> **C**alcified nodules
> **H**emolysis (spurious high Potassium/Bilirubin)
> **O**steomyelitis (if calcaneus is hit)
> **P**oor blood gas accuracy
> **S**purious high glucose (from wet alcohol)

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
