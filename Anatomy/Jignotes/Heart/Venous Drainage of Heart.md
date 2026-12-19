---
status: pending
tags: []
subject: Anatomy
topic: Heart
up: 529
---

# Venous Drainage of Heart

The venous drainage of the heart is primarily achieved through a major venous channel called the [[Coronary sinus]], along with a set of smaller veins that drain directly into the cardiac chambers. 

#### 1. The Coronary sinus
The coronary sinus is the largest vein of the heart. It acts as the principal drainage channel, collecting the majority of the deoxygenated blood from the heart musculature.

*   **Location and Course:** It begins at the left anterior atrioventricular (coronary) sulcus, winds around the left border of the heart, and descends along the posterior part of the atrioventricular groove to reach the crux of the heart.
*   **Termination:** It opens into the smooth posterior part of the [[Right atrium]] (sinus venarum), located between the opening of the inferior vena cava and the tricuspid valve orifice. 
*   **Valve:** The opening is guarded by the **valve of the coronary sinus** (also known as the Thebesian valve) which prevents the backflow of blood during right atrial contraction.

#### 2. Tributaries of the Coronary Sinus
The coronary sinus receives blood from several major cardiac veins.

*   **[[Great cardiac vein]]:** Begins at the apex of the heart, ascends in the anterior interventricular sulcus, and turns left to enter the coronary sulcus. It forms the beginning of the coronary sinus.
*   **Middle cardiac vein:** Begins at the apex and runs backwards in the posterior interventricular sulcus.
*   **Small cardiac vein:** Accompanies the right coronary artery in the posterior atrioventricular groove. It often receives the right marginal vein.
*   **Posterior vein of the left ventricle:** Runs on the diaphragmatic surface of the left ventricle to drain into the coronary sinus.
*   **Oblique vein of the left atrium (Vein of Marshall):** A small vein descending obliquely on the posterior wall of the left atrium. *Embryological note:* It is a remnant of the embryonic left horn of the sinus venosus (left superior vena cava).

**Table: Major Cardiac Veins and their Accompanying Arteries**

| Cardiac Vein | Accompanying Artery | Location / Sulcus |
| :--- | :--- | :--- |
| **Great cardiac vein** | Left anterior descending (LAD) & Circumflex artery | Anterior interventricular & left AV sulcus |
| **Middle cardiac vein** | Posterior interventricular artery (PIVA) | Posterior interventricular sulcus |
| **Small cardiac vein** | Right marginal artery & Right coronary artery | Right anterior & posterior AV sulcus |

#### 3. Veins Opening Directly into the Right Atrium
Not all venous blood from the heart drains into the coronary sinus. Two sets of veins open directly into the heart chambers.

*   **Anterior Cardiac Veins:**
    *   These consist of 3 or 4 small vessels draining the anterior surface of the right ventricle.
    *   They cross the anterior right atrioventricular groove and open *directly* into the anterior part of the right atrium.
    *   *Important:* They are **not** tributaries of the coronary sinus.
*   **Venae cordis minimae (Thebesian Veins):**
    *   These are numerous, microscopic valveless veins present in the walls of all four chambers of the heart.
    *   They open directly into the respective cardiac chambers via small foramina, but are most numerous and prominent in the right atrium. 

> [!warning] Diagram Alert
> anatomical illustration of the posterior surface of the heart showing the coronary sinus and its venous tributaries

#### Mnemonic for Coronary Sinus Tributaries
To remember the tributaries of the coronary sinus, use the mnemonic:
***G**reat **M**inds **S**till **P**onder **O**ver venous drainage*
*   **G**reat cardiac vein
*   **M**iddle cardiac vein
*   **S**mall cardiac vein
*   **P**osterior vein of left ventricle
*   **O**blique vein of left atrium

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
