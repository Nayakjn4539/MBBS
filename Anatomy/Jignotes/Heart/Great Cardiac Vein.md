---
status: pending
tags: []
subject: Anatomy
topic: Heart
up: 533
---

# Great Cardiac Vein

### Origin and Course
*   **Origin:** The great cardiac vein begins at the **apex of the heart**.
*   **Ascending Course:** It ascends along the anterior surface of the heart within the anterior interventricular sulcus (groove). 
*   **Transverse Course:** Upon reaching the upper end of the anterior interventricular sulcus, it curves to the left and enters the left part of the atrioventricular groove (coronary sulcus).
*   It courses around the left border of the heart to reach the posterior/diaphragmatic surface. 

### Anatomical Relations
*   **In the Anterior Interventricular Sulcus:** The vein closely accompanies the Anterior interventricular artery (also known as the Left Anterior Descending or LAD artery). Along this path, the great cardiac vein uniquely *intertwines* around the artery.
*   **In the Coronary Sulcus:** As it turns into the left atrioventricular sulcus, it accompanies the Circumflex artery (a branch of the left coronary artery). 
*   **Left Atrium:** During its course in the coronary sulcus, it runs directly inferior to the left atrial wall.

> [!warning] Diagram Alert
> Anterior and posterior views of the heart demonstrating the great cardiac vein ascending in the anterior interventricular sulcus and curving into the coronary sulcus to form the coronary sinus

### Termination and Drainage
*   **Termination:** The great cardiac vein gradually enlarges and ultimately continues as the [[Coronary sinus]], the main venous drainage channel of the heart, which empties into the [[Right atrium]]. 
*   **Valve:** The junction where the great cardiac vein transitions into the coronary sinus is often marked by the *valve of Vieussens*.
*   **Tributaries Received:** It receives venous blood from the left atrium and from both the right and left ventricles. It also notably receives the *left marginal vein*, which drains the left border of the heart.

### Accompanying Vessels of the Heart
To easily remember the relationships of the cardiac veins to their corresponding arteries, refer to the table below:

| Cardiac Vein | Accompanying Artery | Location |
| :--- | :--- | :--- |
| **Great cardiac vein** | Anterior interventricular artery (LAD) & Circumflex artery | Anterior interventricular sulcus & left coronary sulcus |
| **Middle cardiac vein** | Posterior interventricular artery (PDA) | Posterior interventricular sulcus |
| **Small cardiac vein** | Right marginal artery | Right coronary sulcus / lower margin of right ventricle |

### Mnemonics for Cardiac Veins and Arteries
To remember which major cardiac vein accompanies which artery, remember the phrase:
***"Great Aunt, Middle Post, Small Right"***
*   **Great** (Great cardiac vein) runs with **Aunt** (Anterior interventricular artery).
*   **Middle** (Middle cardiac vein) runs with **Post** (Posterior interventricular artery).
*   **Small** (Small cardiac vein) runs with **Right** (Right marginal artery).

### Clinical Anatomy
*   **Coronary Interventions:** Because the great cardiac vein closely intertwines with the anterior interventricular artery (LAD), extreme care must be taken during bypass surgeries (like CABG) or procedures involving the epicardium to avoid inadvertent venous ligation or injury while isolating the artery.
*   **Cardiac Pacing:** The great cardiac vein provides a retrograde pathway into the epicardial venous system, which electrophysiologists utilize to pass pacemaker leads (for biventricular pacing/cardiac resynchronization therapy) to pace the lateral wall of the left ventricle.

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
