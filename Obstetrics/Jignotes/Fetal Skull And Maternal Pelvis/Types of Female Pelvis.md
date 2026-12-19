---
status: pending
tags: []
subject: Obstetrics
topic: Fetal Skull And Maternal Pelvis
up: 62
---

# Types of Female Pelvis

### Caldwell-Moloy Classification of the Female Pelvis

The structural variations of the [[maternal pelvis]] play a critical role in the mechanics of labor and delivery. Based on the morphology of the pelvic inlet, the pelvis is anatomically classified into four basic types using the Caldwell-Moloy classification. 

> [!warning] Diagram Alert
> shapes of the four basic types of female pelvic inlets according to caldwell and moloy classification

#### 1. Gynecoid Pelvis 
The classic, normal female pelvis most favorable for a successful vaginal delivery.
*   **Incidence:** Occurs in **50%** of women.
*   **Pelvic Inlet:** Circular or slightly elliptical (transversely oval).
*   **Pelvic Cavity:** Broad, round, and spacious.
*   **Side Walls:** Straight.
*   **Ischial Spines:** Blunt and not prominent.
*   **Sacrum:** Well-curved.
*   **Subpubic Angle:** Wide and rounded.
*   **Obstetric Significance:** Highly favorable for normal vertex presentation and spontaneous vaginal delivery. 

#### 2. Anthropoid Pelvis
An ape-like pelvis with a long anteroposterior dimension.
*   **Incidence:** Occurs in **25%** of women.
*   **Pelvic Inlet:** Oval anteroposteriorly (the anteroposterior diameter is longer than the transverse diameter).
*   **Side Walls:** Straight but narrow.
*   **Ischial Spines:** Usually prominent.
*   **Sacrum:** Long and straight (narrow).
*   **Subpubic Angle:** Narrow.
*   **Obstetric Significance:** Fetal head usually engages in the anteroposterior diameter. It strongly predisposes to the occipitoposterior position. A face-to-pubis delivery is very common in this pelvic type.

#### 3. Android Pelvis
The classic male-type pelvis, which poses significant challenges during childbirth.
*   **Incidence:** Occurs in **20%** of women.
*   **Pelvic Inlet:** Heart-shaped (wedge-shaped). 
*   **Forepelvis:** Narrow, with noticeable beaking of the iliopectineal lines.
*   **Pelvic Cavity:** Conical or funnel-shaped.
*   **Side Walls:** Convergent.
*   **Ischial Spines:** Prominent and encroaching into the cavity.
*   **Sacrum:** Flat and inclined forward.
*   **Subpubic Angle:** Narrow.
*   **Obstetric Significance:** 
    *   Predisposes to the occipitoposterior position.
    *   Highly associated with deep transverse arrest and outlet dystocia.
    *   **[[Pelvic Planes and Diameters#Waste Space of Morris|Waste space of Morris]]**: This is a significant anatomical feature seen in the android pelvis where the narrow pubic arch prevents the fetal head from fitting snugly beneath the symphysis pubis, forcing the head backward and wasting the anterior space of the pelvis.

#### 4. Platypelloid Pelvis
A flattened pelvis that is very wide transversely.
*   **Incidence:** Occurs in **5%** of women (the rarest type).
*   **Pelvic Inlet:** Flat and transversely oval (kidney-shaped). The transverse diameter is significantly larger than the anteroposterior diameter.
*   **Pelvic Cavity:** Shallow.
*   **Side Walls:** Divergent.
*   **Ischial Spines:** Blunt.
*   **Sacrum:** Flat.
*   **Subpubic Angle:** Wide.
*   **Obstetric Significance:** Strongly predisposes to asynclitic engagement (the fetal head enters the pelvis tilted to one side, known as asynclitism) and transverse lie.

---

### Summary Table: Caldwell-Moloy Pelvic Types

| Feature | Gynecoid Pelvis | Anthropoid Pelvis | Android Pelvis | Platypelloid Pelvis |
| :--- | :--- | :--- | :--- | :--- |
| **Incidence** | 50% | 25% | 20% | 5% |
| **Inlet Shape** | Round/Elliptical | Oval anteroposteriorly | Heart-shaped | Flat/Transversely oval |
| **Side Walls** | Straight | Straight | Convergent (funneling) | Divergent |
| **Ischial Spines** | Blunt | Prominent | Prominent | Blunt |
| **Subpubic Angle** | Wide | Narrow | Narrow | Wide |
| **Obstetric Impact** | Spontaneous delivery | Face-to-pubis delivery | Deep transverse arrest | Asynclitic engagement |

*Mnemonic to remember the frequency of pelvic types (Most to Least Common):*
**G**irls **A**re **A**lways **P**retty 
(**G**ynecoid 50% > **A**nthropoid 25% > **A**ndroid 20% > **P**latypelloid 5%)

---

### Associated Clinical Syndromes & Contracted Pelves

#### Dystocia Dystrophica Syndrome
A specific clinical condition highly associated with the android pelvis.
*   **Physical Features:** The patient is usually stockily built, obese, with a bull neck, broad shoulders, short thighs, and a male distribution of hair.
*   **Fertility:** Subfertile, often presenting with [[dysmenorrhea]], [[oligomenorrhea]], or irregular periods.
*   **Pregnancy Complications:** Increased incidence of [[preeclampsia]] and a tendency for postmaturity.
*   **Labor Complications:** Uterine inertia is common. The fetal head frequently presents in an occipitoposterior position, ultimately leading to deep transverse arrest or outlet dystocia, generally requiring a [[cesarean section]].

#### Asymmetrically & Symmetrically Contracted Pelves
Developmental, genetic, or acquired skeletal anomalies can severely alter the bony pelvis, rendering it contracted and often necessitating a cesarean section. 

1. **Naegele's Pelvis**
   *   **Pathology:** Congenital absence or osteitis of one sacral ala (wing of the sacrum) and the corresponding sacroiliac joint.
   *   **Mnemonic:** **NALA** – **O**ne **A**la absent in **N**aegele's.
   *   **Mode of Delivery:** Cesarean section.

2. **Robert's Pelvis**
   *   **Pathology:** Very rare condition where *both* sacral alae are absent. The sacrum is completely fused with the innominate bone.
   *   **Mode of Delivery:** Cesarean section.

3. **Scoliotic Pelvis**
   *   **Pathology:** Secondary to scoliosis of the lumbar region. The acetabulum is pushed inwards on the weight-bearing side, causing an asymmetrical deformity where one of the oblique diameters is significantly decreased.

> [!warning] Diagram Alert
> comparison of normal pelvis vs naegele's pelvis vs robert's pelvis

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
