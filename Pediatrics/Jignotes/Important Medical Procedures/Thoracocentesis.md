---
status: pending
tags: []
subject: Pediatrics
topic: Important Medical Procedures
up: 575
---

# Thoracocentesis

### Thoracocentesis (Pleural Tap / Pleural Aspiration)

**Indications**
Thoracocentesis is performed to evacuate fluid or air from the pleural space for:
*   **Diagnostic purposes**: To determine the nature and etiology of the fluid (e.g., in [[pleural effusion]] or empyema).
*   **Therapeutic purposes**: To remove large collections of [[pleural fluid]] that are compromising the patient's ventilatory function, or to provide emergency decompression of a tension pneumothorax.

**Contraindications**
*   An uncooperative child.
*   Uncorrected [[Clotting Factors|coagulopathy]].
*   Persistent inability to draw fluid (which suggests a loculated or organized effusion). If this occurs, further blind attempts should be withheld until the procedure can be performed under radiographic guidance (e.g., ultrasound or [[Computed Tomographyscan|CT scan]]).

**Preparation and Patient Positioning**
*   **Confirmation**: Ensure the presence of fluid clinically and radiologically prior to the procedure. Decubitus X-ray films are helpful in demonstrating free fluid that shifts with movement. Ultrasound is the optimal modality for identifying the safest entry site.
*   **Analgesia and Sedation**: The procedure is uncomfortable; therefore, the child should generally be sedated. Local anesthesia must be infiltrated at the chosen site in all instances.
*   **Positioning**: The infant or child should preferably be seated upright on a firm surface, leaning forward with arms resting over pillows. The back should be as perpendicular to the bed as possible.
*   Employ strict aseptic technique.

**Procedure / Technique**
*   **Landmarks**: For large effusions, the typical site of entry is the angle of the scapula, which corresponds approximately to the **eighth rib interspace**, or the **sixth intercostal space in the scapular line**. For localized effusions, the site should be chosen over the area of maximum dullness on percussion.
*   **Equipment**: Use an appropriate catheter-over-needle device, a large-bore needle, or a suitably sized trocar (12–18 gauge, 7.5 cm length). If thick pus is expected (as in an empyema), a wide-bore instrument or a bone-marrow aspiration needle is highly useful. Attach a three-way stopcock/tap and a 10–20 mL syringe to the needle prior to skin puncture.
*   **Insertion**:
    *   The needle must be introduced **immediately above the superior edge of the lower rib** to avoid puncturing the intercostal artery and vein, which run along the inferior margin of the rib above.
    *   Advance the needle slowly in a forward and slightly medial direction.
    *   Maintain slight negative pressure on the syringe so that fluid is drawn off as soon as the pleural effusion is entered. 
    *   Once in the pleural space and fluid is aspirated, advance the catheter while withdrawing the needle. 
*   **Aspiration**: Aspirate the fluid fairly slowly. Use the three-way stopcock to strictly control the aspiration and prevent environmental air from entering the pleural space. Collect the aspirate in sterile containers for cytological, biochemical, and microbiological analysis.
*   **Post-Procedure**: Antibiotics may be instilled directly into the cavity upon completion, if indicated. Cover the puncture wound with a sterile occlusive dressing or swab to prevent leakage. If repeated taps are needed, avoid using the exact same puncture site.

**Emergency Needle Thoracocentesis for Tension Pneumothorax**
*   In the case of a life-threatening tension pneumothorax, do not wait for an X-ray. 
*   Immediately insert a needle with a cannula in the **second intercostal space** in the mid-clavicular line (just below the midpoint of the ipsilateral clavicle) until a ‘hissing noise’ of air is heard. This allows the tension to decompress rapidly. 
*   This emergency measure must be followed by the insertion of a formal chest drain connected to an underwater seal.

> [!warning] Diagram Alert
> Illustration showing the posterior view of a child in the correct upright, leaning-forward position for thoracocentesis, highlighting the anatomical landmarks and demonstrating the needle insertion just above the superior margin of the rib to avoid the neurovascular bundle.

**Complications**
*   Puncture of the intercostal artery leading to severe hemorrhage.
*   Iatrogenic development of a [[pneumothorax]] or hemothorax.
*   Malposition of the thoracocentesis needle resulting in injury to the lung parenchyma or abdominal viscera (if inserted too low).
*   Infection.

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
