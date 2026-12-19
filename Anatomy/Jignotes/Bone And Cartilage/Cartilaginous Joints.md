---
status: pending
tags: []
subject: Anatomy
topic: Bone And Cartilage
up: 22
---

# Cartilaginous Joints

In cartilaginous joints, the articulating bones are joined entirely by cartilage, lacking a joint cavity. These joints allow for varying degrees of movement depending on the type of cartilage involved and are classified into two main types: **Primary Cartilaginous Joints** and **Secondary Cartilaginous Joints**.

---

#### 1. Primary Cartilaginous Joints (Synchondrosis)
Also known as **hyaline cartilage joints**, these articulations are formed when bones are united by a plate of [[hyaline cartilage]].

*   **Characteristics:**
    *   **Mobility:** They are immovable and structurally very strong.
    *   **Lifespan:** These joints are typically temporary in nature. 
    *   **Fate:** After reaching a certain age, the intervening hyaline cartilage plate completely ossifies and is replaced by bone, a process known as synostosis. 
*   **Key Examples:**
    *   The joint between the epiphysis and diaphysis of a growing long bone (the epiphyseal plate).
    *   Spheno-occipital joint (between the sphenoid and occipital bones at the base of the skull).
    *   First chondrosternal joint (between the first rib and the manubrium of the sternum).
    *   Costochondral joints (between the ribs and their respective costal cartilages).

> [!warning] Diagram Alert
> diagram showing the structure of a primary cartilaginous joint in a growing long bone with the epiphyseal plate separating the epiphysis and diaphysis

---

#### 2. Secondary Cartilaginous Joints (Symphysis)
Also known as **fibrocartilaginous joints**, these are robust joints where the articular surfaces of the bones are covered by a thin layer of hyaline cartilage, but are united by a thick, compressible pad or disc of [[fibrocartilage]]. 

*   **Characteristics:**
    *   **Lifespan:** Unlike primary cartilaginous joints, these are permanent joints that persist throughout life.
    *   **Location:** Typically found exclusively in the median plane of the body.
    *   **Mobility:** They permit a limited degree of movement. The flexibility is directly dependent on the thickness of the compressible fibrocartilage pad. 
    *   **Evolutionary aspect:** They are often considered to represent an intermediate stage in the evolution of [[synovial joints]].
    *   **Structural Support:** These joints are heavily bound by strong, tightly adherent, dense connective tissues. Collagenous ligaments extend from the [[periosteum]] of the articulating bones and blend with the perichondria, although they do not form a complete joint capsule. This design allows them to withstand a high range of stresses including compression, tension, and shear.
*   **Key Examples:**
    *   [[Pubic symphysis]].
    *   [[Manubriosternal joint]].
    *   Intervertebral joints (the articulations between the vertebral bodies mediated by intervertebral discs).
*   **Clinical Pearl / Exception:** 
    *   The symphysis menti (the joint uniting the two halves of the fetal mandible) is a misnomer. Though named a symphysis, it actually ossifies completely and becomes a synostosis by the end of the first year of life.

> [!warning] Diagram Alert
> cross section showing a secondary cartilaginous joint with the hyaline cartilage covering the bone ends and an intervening thick pad of fibrocartilage such as an intervertebral disc

---

### Summary and Comparison

| Feature | Primary Cartilaginous Joint (Synchondrosis) | Secondary Cartilaginous Joint (Symphysis) |
| :--- | :--- | :--- |
| **Connecting Tissue** | Hyaline cartilage plate. | Hyaline cartilage covering bone ends, united by a fibrocartilage disc. |
| **Mobility** | Immovable (Synarthrosis). | Slightly movable (Amphiarthrosis). |
| **Permanence** | Temporary (typically replaced by bone via synostosis). | Permanent (persists throughout life). |
| **Location** | Can be found in various locations (e.g., long bones, skull base). | Always restricted to the median plane of the body. |
| **Examples** | Epiphyseal plate, Spheno-occipital joint, Costochondral joints. | Pubic symphysis, Manubriosternal joint, Intervertebral discs. |

---
**Mnemonics**

*   To remember **Primary Cartilaginous Joint** examples, think of **"SEC"**:
    *   **S**pheno-occipital joint
    *   **E**piphyseal plate
    *   **C**ostochondral joints (and 1st Chondrosternal)
*   To remember **Secondary Cartilaginous Joint** examples, think of **"PIM"** (all in the midline):
    *   **P**ubic symphysis
    *   **I**ntervertebral discs
    *   **M**anubriosternal joint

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
