---
status: pending
tags: []
subject: Ophthalmology
topic: Surgical Equipments
up: 290
---

# Epilation Forceps

### Description and Structure
*   **Definition:** Epilation forceps are small, stout surgical forceps designed specifically for the mechanical removal of hair (cilia).
*   **Key Features:**
    *   **Build:** They have a stout handle to provide a firm grip.
    *   **Tips:** The working ends are **blunt and flat** (broad tips).
    *   **Mechanism:** The flat ends ensure a firm grasp on the fine eyelash without cutting it, allowing for traction to pull the hair out from the root.

> [!warning] Diagram Alert
> Drawing of Epilation Forceps showing the stout handle and the flat, blunt, broad tips used for grasping eyelashes

### Indications and Uses
The primary function is the removal of eyelashes (cilia) in various pathological conditions:

1.  **Trichiasis:**
    *   Used to remove misdirected eyelashes that are rubbing against the [[cornea]] or conjunctiva.
    *   This relieves foreign body sensation and prevents corneal complications like abrasions and ulcers.

2.  **Distichiasis:**
    *   Used to remove cilia from an abnormal extra row of lashes emerging from the Meibomian gland orifices.

3.  **External Hordeolum (Stye):**
    *   Epilation of the affected eyelash is performed to facilitate the drainage of pus from the infected lash follicle.
    *   This aids in the evacuation of the abscess contents.

4.  **Post-Procedural Removal:**
    *   Used to remove loosened cilia and destroyed follicles following procedures like **Electrolysis** or **Cryolysis** (Cryoepilation).

5.  **Foreign Body Removal:**
    *   Occasionally used to remove loose cilia that may have become lodged in the lacrimal punctum.

### Clinical Implications and Limitations

*   **Temporary Measure:** Simple mechanical epilation using these forceps is palliative. The lashes typically regrow within **3 to 4 weeks**.
*   **Regrowth Characteristics:** Recurrent lashes may grow back stiffer and shorter, potentially causing more irritation to the cornea than the original lashes.
*   **Definitive Treatment:** Because epilation is temporary, definitive treatments for conditions like trichiasis often require electrolysis, cryotherapy, or surgical correction (e.g., anterior lamellar resection or tarsal fracture).

### Sterilization
*   Like most metallic ophthalmic surgical instruments, epilation forceps can be sterilized using **autoclaving** (steam sterilization).
*   Chemical sterilization (e.g., with Savlon or Spirit) may be used for rapid disinfection in outpatient settings, though autoclaving is preferred for sterility.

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
