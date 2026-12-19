---
status: pending
tags: []
subject: Anatomy
topic: Pelvic Muscles
up: 685
---

# Piriformis

### Piriformis Muscle

**Origin, Insertion, Nerve Supply, and Action**

| Feature | Anatomical Description |
| :--- | :--- |
| **Origin** | • Pelvic surface of the middle three pieces of the sacrum (by three digitations)<br>• Upper margin of the greater sciatic notch |
| **Insertion** | The rounded tendon inserts into the apex of the greater trochanter of the femur |
| **Nerve Supply** | Ventral rami of **S1 and S2** |
| **Action** | • **Laterally rotates** the extended femur at the hip joint<br>• **Abducts** the flexed femur at the hip joint |

> [!warning] Diagram Alert
> posterior view of the gluteal region showing the piriformis muscle exiting the greater sciatic foramen with neurovascular structures emerging above and below it

### Topographical Relations and Key Features

The piriformis is a short lateral rotator of the hip joint that originates within the pelvis but functions primarily as a muscle of the lower limb. It serves as the **key landmark of the gluteal region**. 

*   **Exit Pathway:** The muscle leaves the pelvis by passing through the greater sciatic foramen, nearly completely filling this space. 
*   **Muscular Relations:** It lies inferior and parallel to the posterior border of the gluteus medius muscle. 

Because it occupies the greater sciatic foramen, the neurovascular structures exiting the pelvis into the gluteal region are classified based on their relationship to the piriformis muscle:

**1. Structures passing *above* the Piriformis:**
*   Superior gluteal nerve
*   Superior gluteal vessels (artery and vein)

**2. Structures passing *below* the Piriformis:**
*   [[Sciatic nerve]]
*   Inferior gluteal nerve
*   Inferior gluteal vessels
*   Posterior cutaneous nerve of the thigh
*   Nerve to quadratus femoris
*   Pudendal nerve
*   Internal pudendal vessels
*   Nerve to obturator internus

### Clinical Anatomy

*   **Piriformis syndrome:** A painful neuromuscular condition occurring when the piriformis muscle spasms or hypertrophies, thereby compressing the sciatic nerve against the bony pelvis. This leads to deep, aching pain in the buttock that can radiate down the posterior thigh and leg (classic sciatica presentation). 
*   **Intramuscular Injections:** The piriformis and the underlying sciatic nerve lie in the lower quadrants of the gluteal region. To avoid paralyzing or injuring the sciatic nerve, intramuscular gluteal injections are always administered in the **upper outer (anterosuperior) quadrant** of the buttock.

### Mnemonics

**Mnemonic for the 6 Lateral Rotators of the Hip:** 
*“**P**iece **G**oods **O**ften **G**o **O**n **Q**uilts”*
*   **P**iriformis
*   **G**emellus superior
*   **O**bturator internus
*   **G**emellus inferior
*   **O**bturator externus
*   **Q**uadratus femoris

**Mnemonic for structures passing BELOW the Piriformis:**
*“**S**ome **I**rish **P**atients **P**refer **N**erve **N**umbing”*
*   **S**ciatic nerve
*   **I**nferior gluteal nerve & vessels
*   **P**udendal nerve / Internal **P**udendal vessels
*   **P**osterior cutaneous nerve of thigh
*   **N**erve to obturator internus
*   **N**erve to quadratus femoris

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
