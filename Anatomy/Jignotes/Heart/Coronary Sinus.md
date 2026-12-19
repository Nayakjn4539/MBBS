---
status: pending
tags: []
subject: Anatomy
topic: Heart
up: 530
---

# Coronary Sinus

The coronary sinus is the largest venous drainage channel of the heart, responsible for carrying the majority of the deoxygenated blood from the heart muscle back into the systemic circulation. 

#### Location and Course
*   **Beginning:** It begins at the left anterior atrioventricular sulcus where it receives the great cardiac vein.
*   **Course:** It winds around the left border of the heart and descends along the posterior part of the atrioventricular groove (coronary sulcus). 
*   **Termination:** It empties into the smooth posterior part of the [[right atrium]] (known as the sinus venarum).
*   **Valve:** The opening of the coronary sinus in the right atrium is guarded by the **Thebesian valve** (valve of the coronary sinus).

#### Embryological Derivation
*   **Coronary Sinus:** Develops from the **left horn of the sinus venosus**.
*   **Oblique Vein of the Left Atrium:** One of its tributaries, also known as the vein of Marshall, is formed from the embryological **left common cardinal vein**.

> [!warning] Diagram Alert
> posterior view of the heart showing the atrioventricular groove, the coronary sinus, and its tributaries draining into the right atrium

#### Tributaries of the Coronary Sinus
The coronary sinus receives several major cardiac veins. It is highly clinically relevant to know which arteries accompany these venous tributaries on the surface of the heart.

| Venous Tributary | Accompanying Artery |
| :--- | :--- |
| **Great cardiac vein** | Anterior interventricular artery (Left Anterior Descending / LAD) |
| **Middle cardiac vein** | Posterior interventricular artery (PIVA) |
| **Small cardiac vein** | Right marginal artery (branch of Right Coronary Artery) |
| **Posterior vein of left ventricle** | *No specific major named artery (runs on the diaphragmatic surface of the left ventricle)* |
| **Oblique vein of left atrium** | *No accompanying artery (remnant of embryonic left common cardinal vein)* |

*Mnemonic to remember the tributaries of the Coronary Sinus:*
**G**reat **M**en **S**ing **P**oems **O**ften
*   **G**reat cardiac vein
*   **M**iddle cardiac vein
*   **S**mall cardiac vein
*   **P**osterior vein of the left ventricle
*   **O**blique vein of the left atrium

#### Exceptions: Veins NOT Draining into the Coronary Sinus
Not all venous blood from the heart drains into the coronary sinus. The following veins open *directly* into the heart chambers:
1.  **Anterior cardiac veins:** Typically 2 to 4 small veins that cross the right atrioventricular groove to open directly into the anterior wall of the right atrium.
2.  **Venae cordis minimae (Thebesian veins):** Microscopic veins that open directly into various chambers of the heart, most numerously in the right atrium.

#### Anatomical and Clinical Significance
*   **Triangle of Koch:** The opening of the coronary sinus is a critical anatomical landmark. It forms the posteroinferior boundary of the Triangle of Koch. The other boundaries are the septal leaflet of the tricuspid valve and the Tendon of Todaro. This triangle is surgically significant because it contains the atrioventricular node (AV node). 
*   **Cardiac Dominance & Venous Drainage:** While the arterial supply to the heart shows "dominance" (right or left based on the origin of the posterior interventricular artery), the venous drainage via the coronary sinus remains remarkably constant.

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
