---
status: pending
tags: []
subject: Anatomy
topic: Heart
up: 524
---

# Conducting System of the Heart

### Anatomy of the Conducting System of the Heart

The conducting system of the heart is composed of specialized myocardium designed specifically for the rapid initiation and conduction of cardiac electrical impulses. Unlike skeletal muscle, cardiac muscle possesses an inherent *myogenic rhythm* (the ability to contract and relax spontaneously), which is coordinated by this system. The fibers of the conducting system are finer than regular myocardial fibers and remain completely cross-striated.

#### Sequence of Impulse Propagation
**Mnemonic:** **S**end **A** **B**ig **P**ulse
*   **S**: Sinuatrial node (SA Node)
*   **A**: Atrioventricular node (AV Node)
*   **B**: Bundle of His (AV Bundle) & Bundle Branches
*   **P**: Purkinje fibers

> [!warning] Diagram Alert
> A schematic drawing of a coronal section of the heart showing the pathway of the electrical impulse from the SA node in the right atrium, down to the AV node, through the Bundle of His, splitting into the right and left bundle branches, and terminating in the Purkinje fibers along the ventricular walls.

#### Components of the Conducting System

**1. Sinuatrial Node (SA Node)**
*   **Function**: It serves as the natural **pacemaker** of the heart, generating the initial electrical impulse.
*   **Location**: It is situated in the upper part of the *crista terminalis*, near the opening of the superior vena cava into the right atrium. 

**2. Atrioventricular Node (AV Node)**
*   **Function**: Acts as a crucial *delay center*, ensuring that the atria contract and empty their blood into the ventricles before ventricular contraction begins. It is also capable of independently generating impulses at a slower rate of 40 to 60 beats/minute.
*   **Location**: It is smaller than the SA node and is located in the lower and dorsal part of the atrial septum. It lies within the **Triangle of Koch**.
    *   *Boundaries of the Triangle of Koch*: The opening of the coronary sinus, the tendon of Todaro, and the septal leaflet of the tricuspid valve.

**3. Atrioventricular Bundle (Bundle of His)**
*   **Function**: It forms the *only* muscular electrical connection between the atrial and ventricular musculatures. 
*   **Location and Course**: It begins at the AV node, crosses the insulating AV ring, and descends along the posteroinferior border of the membranous part of the interventricular septum. 

**4. Right and Left Bundle Branches**
*   At the upper border of the muscular part of the interventricular septum, the AV bundle divides into the right and left branches.
*   **Right Bundle Branch**: Courses down the right side of the septum and passes through the **septomarginal trabecula (moderator band)** to reach the anterior papillary muscle of the right ventricle.
*   **Left Bundle Branch**: Pierces the septum and radiates extensively over the subendocardial surface of the left ventricle.

**5. Purkinje Fibers (Subendocardial Branches)**
*   **Function**: The terminal conducting network that distributes the electrical impulses rapidly to the ventricular muscle cells (myocytes) to ensure coordinated ventricular contraction.

#### Blood Supply to the Conducting System

The arterial supply of the conducting system is highly specific and relies heavily on both the left and right Coronary arteries. 

| **Structure** | **Arterial Supply** |
| :--- | :--- |
| **SA Node** | Right coronary artery (65% of cases) or Circumflex artery (35% of cases) |
| **AV Node** | Right coronary artery |
| **Bundle of His** | Branches from both the Right and Left coronary arteries |
| **Right Bundle Branch** | Left coronary artery (specifically, it is *not* supplied by the right coronary artery) |
| **Left Bundle Branch** | Left coronary artery |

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
