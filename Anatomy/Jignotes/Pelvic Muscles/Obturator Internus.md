---
status: pending
tags: []
subject: Anatomy
topic: Pelvic Muscles
up: 684
---

# Obturator Internus

### Obturator Internus Muscle

#### 1. Overview
The obturator internus is a thick, fan-shaped muscle situated partly within the lesser pelvis and partly in the gluteal region. It is functionally classified as one of the short lateral rotators of the hip joint. 

#### 2. Attachments
The muscle fibers converge towards a central tendon that makes a sharp 90-degree turn to exit the pelvic cavity, acting as a pulley over the bony margin of the pelvis.

| Aspect | Anatomical Details |
| :--- | :--- |
| **Origin** | Arises from the anterolateral wall of the true pelvis, the deep (pelvic) surface of the obturator membrane, and the surrounding pelvic bones (including the posterior surface of the body of the pubis). |
| **Course** | The tendon narrows and passes out of the pelvis through the lesser sciatic foramen. |
| **Insertion** | Inserts into the medial surface/side of the greater trochanter of the femur, blending with the tendons of the superior and inferior gemelli. |

#### 3. Nerve Supply and Actions
| Feature | Details |
| :--- | :--- |
| **Nerve Supply** | Nerve to the obturator internus (Root value: L5, S1). |
| **Primary Actions** | • **Lateral rotation:** Powerfully laterally rotates the extended femur at the hip joint. <br> • **Abduction:** Abducts the flexed femur at the hip joint. |
| **Secondary Function** | Acts as a dynamic stabilizer of the hip joint by keeping the head of the femur firmly secured within the acetabulum. |

*Mnemonic for the short lateral rotators of the hip (Superior to Inferior):*
**P**iece **G**oods **O**ften **G**o **O**n **Q**uitting 
(**P**iriformis, **G**emellus superior, **O**bturator internus, **G**emellus inferior, **O**bturator externus, **Q**uadratus femoris).

#### 4. Important Anatomical Relations and Fascia
The obturator internus is a critical landmark in the pelvis and perineum due to its extensive fascial relations:
*   **Obturator Fascia:** The pelvic surface of the muscle is covered by a dense fascial layer known as the obturator fascia.
*   **Lateral Wall of the Ischioanal Fossa:** The muscle and its overlying fascia form the lateral boundary of the fat-filled ischioanal fossa situated in the anal triangle of the perineum.
*   **Pudendal Canal (Alcock's Canal):** In the lower part of the obturator fascia, a fascial split forms the [[pudendal canal]], which transmits the pudendal nerve and the internal pudendal vessels to the perineum.
*   **Origin of the Pelvic Diaphragm:** A thickened linear condensation of the obturator fascia over the middle of the obturator internus forms the *tendinous arch of the levator ani*, providing a broad line of origin for the levator ani muscle (the primary component of the pelvic floor).

> [!warning] Diagram Alert
> anatomical illustration showing the origin of the obturator internus from the pelvic wall, its course through the lesser sciatic foramen, and its insertion onto the greater trochanter, alongside its relationship to the pudendal canal

#### 5. Clinical and Radiological Significance
*   **MRI Visualization:** The obturator internus is a distinct, easily recognizable muscle on T2-weighted coronal and axial MRI scans of the female and male pelvic cavities, acting as a boundary marker for evaluating the extent of pelvic masses or ischioanal abscesses.
*   **Ischioanal Abscess:** Infections in the ischioanal fossa are surgically and anatomically restricted laterally by the strong fascia of the obturator internus. 
*   **Pudendal Nerve Block:** Since the pudendal nerve runs within the pudendal canal embedded in the fascia of the obturator internus, understanding the muscle's contour is essential for administering a transvaginal or perineal pudendal nerve block during childbirth or pelvic procedures.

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
