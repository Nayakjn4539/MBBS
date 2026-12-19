---
status: pending
tags: []
subject: Anatomy
topic: Abdomen Bones
up: 548
---

# Ilium

### General Features
The ilium (Latin for *flank*) forms the upper, expanded, plate-like portion of the Hip bone. It is the largest of the three components of the hip bone and its lower portion forms the upper two-fifths of the [[Acetabulum]]. 

### Ends of the Ilium
The ilium presents two distinct ends:

*   **Upper End (Iliac crest)**: This is the broad, convex superior margin of the bone. 
    *   **Highest Point**: Situated slightly behind the midpoint of the crest, it lies at the level of the interval between the L3 and L4 vertebral spines.
    *   **Anterior Superior Iliac Spine (ASIS)**: The prominent anterior end of the crest, easily palpable in the living body.
    *   **Posterior Superior Iliac Spine (PSIS)**: The posterior end of the crest, marked on the surface of the body by a visible dimple approximately 5 cm lateral to the second sacral spine (S2).
    *   **Morphological Divisions**: The crest is divided into a long ventral segment (anterior two-thirds) and a short dorsal segment (posterior one-third). 
        *   *Ventral Segment*: Consists of an outer lip, an inner lip, and an intermediate area. The **tubercle of the iliac crest** forms an elevation on the outer lip about 5 cm behind the ASIS.
        *   *Dorsal Segment*: Presents a lateral slope and a medial slope separated by a ridge.
*   **Lower End**: The smaller, constricted inferior portion that fuses with the pubis and ischium within the acetabulum.

### Borders of the Ilium
The ilium features three borders separating its surfaces:

*   **Anterior Border**: Extends downwards from the ASIS to the acetabulum. Its lower portion presents a large, rough, and triangular elevated area known as the **anterior inferior iliac spine (AIIS)**.
*   **Posterior Border**: Extends from the PSIS downwards to the posterior margin of the hip bone. It features the **posterior inferior iliac spine (PIIS)** and forms the upper boundary of the massive **greater sciatic notch**.
*   **Medial Border**: Runs along the inner aspect of the bone, separating the iliac fossa from the sacropelvic surface. 

### Surfaces of the Ilium
The ilium presents distinct lateral and medial surfaces:

**1. Inner (Medial) Surface**
This surface is divided by the medial border into two main areas:
*   **Iliac Fossa**: A large, smooth, concave area located in front of the medial border, forming the lateral wall of the false pelvis. 
*   **Sacropelvic Surface**: An uneven area located behind the medial border, which is further subdivided into three distinct regions:
    *   *Iliac Tuberosity*: A large, roughened, and raised upper area located just below the dorsal segment of the iliac crest. 
    *   *Auricular Surface*: An ear-shaped, pitted articular surface located anteroinferior to the iliac tuberosity, which articulates with the sacrum to form the [[Sacroiliac joint]].
    *   *Pelvic Surface*: A smooth area anteroinferior to the auricular surface that contributes to the lateral wall of the true pelvis.
    *   *Preauricular Sulcus*: A groove located along the upper border of the greater sciatic notch, which is notably deeper in females.

**2. Outer (Lateral/Gluteal) Surface**
The expansive outer surface is primarily marked by curved lines (gluteal lines) that divide the area for the expansive attachments of the gluteal muscles. 

| Feature | Location / Description |
| :--- | :--- |
| **ASIS** | Anterior end of the iliac crest; important palpable landmark. |
| **PSIS** | Posterior end of the iliac crest; corresponding to the sacral dimple. |
| **Tubercle of Iliac Crest** | Prominence on the outer lip of the ventral segment, ~5 cm behind ASIS. |
| **Greater Sciatic Notch** | Deep indentation below the PIIS on the posterior border. |

### Clinical Anatomy
*   **Bone Marrow Biopsy**: Because the iliac crest is superficial and easily accessible, it is a primary and safe site for extracting bone marrow biopsies in clinical evaluations of conditions like anemia or leukemia. 
*   **Orientation and Side Determination**: To correctly identify the side of the bone, hold it with the expanded fan-like portion superiorly and ensure the cup-shaped acetabulum is directed laterally. 

***

**Mnemonic to remember the four major spines of the Ilium:**
**A**lways **A**im, **P**lay **P**erfectly!
*   **A**SIS (Anterior Superior Iliac Spine)
*   **A**IIS (Anterior Inferior Iliac Spine)
*   **P**SIS (Posterior Superior Iliac Spine)
*   **P**IIS (Posterior Inferior Iliac Spine)

> [!warning] Diagram Alert
> lateral and medial views of the right ilium highlighting the borders spines articular surfaces and iliac fossa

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
